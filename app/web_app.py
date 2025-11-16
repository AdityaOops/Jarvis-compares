#!/usr/bin/env python3
"""
Jarvis Compares - Web Interface
Flask web application for easy document comparison through browser
"""

import os
import sys
import traceback
from pathlib import Path
from datetime import datetime
from flask import Flask, render_template, request, send_file, jsonify, redirect, url_for
from werkzeug.utils import secure_filename
import subprocess
import json

# Create Flask app
app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 100 * 1024 * 1024  # 100MB max file size
app.config['UPLOAD_FOLDER'] = '/tmp/jarvis-uploads'
app.config['OUTPUT_FOLDER'] = '/output'

# Ensure directories exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# Allowed file extensions
ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'jpeg', 'png', 'tiff', 'bmp'}

def allowed_file(filename):
    """Check if file extension is allowed."""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def get_file_size_mb(filepath):
    """Get file size in MB."""
    return os.path.getsize(filepath) / (1024 * 1024)


@app.route('/')
def index():
    """Main page with upload form."""
    return render_template('index.html')


@app.route('/health')
def health():
    """Health check endpoint for Docker."""
    return jsonify({'status': 'healthy', 'service': 'jarvis-compares'}), 200


@app.route('/compare', methods=['POST'])
def compare_documents():
    """Handle document comparison request."""
    try:
        # Check if files were uploaded
        if 'old_doc' not in request.files or 'new_doc' not in request.files:
            return jsonify({'error': 'Both old and new documents are required'}), 400
        
        old_file = request.files['old_doc']
        new_file = request.files['new_doc']
        
        # Check if files were selected
        if old_file.filename == '' or new_file.filename == '':
            return jsonify({'error': 'Please select both files'}), 400
        
        # Check file extensions
        if not allowed_file(old_file.filename) or not allowed_file(new_file.filename):
            return jsonify({'error': f'Allowed file types: {", ".join(ALLOWED_EXTENSIONS)}'}), 400
        
        # Get parameters
        dpi = int(request.form.get('dpi', os.getenv('DEFAULT_DPI', '200')))
        sensitivity = float(request.form.get('sensitivity', os.getenv('DEFAULT_SENSITIVITY', '0.15')))
        
        # Validate parameters
        if not (50 <= dpi <= 600):
            return jsonify({'error': 'DPI must be between 50 and 600'}), 400
        if not (0.05 <= sensitivity <= 0.50):
            return jsonify({'error': 'Sensitivity must be between 0.05 and 0.50'}), 400
        
        # Save uploaded files
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        old_filename = secure_filename(f"{timestamp}_old_{old_file.filename}")
        new_filename = secure_filename(f"{timestamp}_new_{new_file.filename}")
        
        old_path = os.path.join(app.config['UPLOAD_FOLDER'], old_filename)
        new_path = os.path.join(app.config['UPLOAD_FOLDER'], new_filename)
        
        old_file.save(old_path)
        new_file.save(new_path)
        
        # Create unique output directory for this comparison
        output_dir = os.path.join(app.config['OUTPUT_FOLDER'], timestamp)
        os.makedirs(output_dir, exist_ok=True)
        
        # Run comparison
        print(f"Starting comparison: {old_filename} vs {new_filename}")
        print(f"Parameters: DPI={dpi}, Sensitivity={sensitivity}")
        
        cmd = [
            'python', '/app/compare_engineering_docs.py',
            old_path,
            new_path,
            '--output-dir', output_dir,
            '--dpi', str(dpi),
            '--sensitivity', str(sensitivity)
        ]
        
        # Run comparison subprocess
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=600  # 10 minute timeout
        )
        
        # Clean up uploaded files
        try:
            os.remove(old_path)
            os.remove(new_path)
        except:
            pass
        
        if result.returncode != 0:
            error_msg = result.stderr if result.stderr else result.stdout
            print(f"Comparison failed: {error_msg}")
            return jsonify({
                'error': 'Comparison failed',
                'details': error_msg
            }), 500
        
        # Check if output files were created
        pdf_path = os.path.join(output_dir, 'comparison_marked.pdf')
        excel_path = os.path.join(output_dir, 'comparison_report.xlsx')
        
        if not os.path.exists(pdf_path) or not os.path.exists(excel_path):
            return jsonify({'error': 'Output files were not created'}), 500
        
        # Success response
        return jsonify({
            'success': True,
            'message': 'Comparison completed successfully',
            'timestamp': timestamp,
            'files': {
                'pdf': f'/download/{timestamp}/comparison_marked.pdf',
                'excel': f'/download/{timestamp}/comparison_report.xlsx'
            }
        })
    
    except subprocess.TimeoutExpired:
        return jsonify({'error': 'Comparison timed out. Try reducing DPI or file size.'}), 500
    except Exception as e:
        print(f"Error during comparison: {str(e)}")
        traceback.print_exc()
        return jsonify({'error': f'Server error: {str(e)}'}), 500


@app.route('/download/<timestamp>/<filename>')
def download_file(timestamp, filename):
    """Download result files."""
    try:
        file_path = os.path.join(app.config['OUTPUT_FOLDER'], timestamp, filename)
        
        if not os.path.exists(file_path):
            return jsonify({'error': 'File not found'}), 404
        
        return send_file(
            file_path,
            as_attachment=True,
            download_name=filename
        )
    except Exception as e:
        print(f"Error downloading file: {str(e)}")
        return jsonify({'error': str(e)}), 500


@app.route('/results')
def list_results():
    """List all comparison results."""
    try:
        results = []
        output_dir = Path(app.config['OUTPUT_FOLDER'])
        
        for folder in sorted(output_dir.iterdir(), reverse=True):
            if folder.is_dir():
                pdf_path = folder / 'comparison_marked.pdf'
                excel_path = folder / 'comparison_report.xlsx'
                
                if pdf_path.exists() and excel_path.exists():
                    results.append({
                        'timestamp': folder.name,
                        'pdf_size': f"{get_file_size_mb(pdf_path):.2f} MB",
                        'excel_size': f"{get_file_size_mb(excel_path):.2f} MB",
                        'pdf_url': f'/download/{folder.name}/comparison_marked.pdf',
                        'excel_url': f'/download/{folder.name}/comparison_report.xlsx'
                    })
        
        return jsonify({'results': results})
    except Exception as e:
        return jsonify({'error': str(e)}), 500


@app.route('/settings')
def get_settings():
    """Get current settings."""
    return jsonify({
        'default_dpi': int(os.getenv('DEFAULT_DPI', '200')),
        'default_sensitivity': float(os.getenv('DEFAULT_SENSITIVITY', '0.15')),
        'max_file_size_mb': app.config['MAX_CONTENT_LENGTH'] / (1024 * 1024),
        'allowed_extensions': list(ALLOWED_EXTENSIONS)
    })


if __name__ == '__main__':
    print("=" * 60)
    print("🤖 JARVIS COMPARES - Web Interface Starting")
    print("=" * 60)
    print(f"Access the web interface at: http://localhost:5000")
    print(f"Upload folder: {app.config['UPLOAD_FOLDER']}")
    print(f"Output folder: {app.config['OUTPUT_FOLDER']}")
    print(f"Default DPI: {os.getenv('DEFAULT_DPI', '200')}")
    print(f"Default Sensitivity: {os.getenv('DEFAULT_SENSITIVITY', '0.15')}")
    print("=" * 60)
    
    # Run Flask app
    app.run(
        host='0.0.0.0',  # Listen on all network interfaces
        port=5000,
        debug=False  # Set to True for development
    )
