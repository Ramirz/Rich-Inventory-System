"""
IT Computer Inventory Management System
Flask Application with Role-Based Access Control
"""

from flask import Flask, render_template, request, redirect, url_for, flash, session, send_file, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
import pandas as pd
import openpyxl
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import os
from datetime import datetime, timedelta
import io

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-in-production'  # Change this in production!

# File paths
INVENTORY_FILE = 'inventory.xlsx'
USERS_FILE = 'users.xlsx'
REPLACEMENT_PARTS_FILE = 'replacement_parts.xlsx'

# Initialize database files
def init_databases():
    """Initialize all Excel database files with headers if they don't exist"""
    
    # Initialize inventory file
    if not os.path.exists(INVENTORY_FILE):
        df = pd.DataFrame(columns=[
            'Asset Tag/ID', 'Serial Number', 'Specification', 'Modified Specification',
            'Assigned To', 'Department', 'Location', 'Status', 'Notes'
        ])
        df.to_excel(INVENTORY_FILE, index=False)
    
    # Initialize users file
    if not os.path.exists(USERS_FILE):
        df = pd.DataFrame(columns=['Username', 'Password', 'Role', 'Full Name', 'Email'])
        # Create default admin account
        admin_password = generate_password_hash('admin123')
        df = pd.DataFrame([{
            'Username': 'admin',
            'Password': admin_password,
            'Role': 'admin',
            'Full Name': 'System Administrator',
            'Email': 'admin@company.com'
        }])
        df.to_excel(USERS_FILE, index=False)
    
    # Initialize replacement parts file
    if not os.path.exists(REPLACEMENT_PARTS_FILE):
        df = pd.DataFrame(columns=[
            'Asset Tag/ID', 'Date', 'Replacement Parts', 'Date Purchase', 'Approval',
            'I.T. Name', 'Remarks', 'Other Concern/Troubleshoot'
        ])
        df.to_excel(REPLACEMENT_PARTS_FILE, index=False)

init_databases()

# Authentication decorators
def login_required(f):
    """Decorator to require login for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """Decorator to require admin role for routes"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Please log in to access this page.', 'warning')
            return redirect(url_for('login'))
        if session.get('role') != 'admin':
            flash('Admin access required for this page.', 'danger')
            return redirect(url_for('dashboard'))
        return f(*args, **kwargs)
    return decorated_function

# Helper functions
def get_inventory_data():
    """Read and return inventory data from Excel"""
    try:
        df = pd.read_excel(INVENTORY_FILE)
        df = df.fillna('')  # Replace NaN with empty strings
        return df
    except Exception as e:
        print(f"Error reading inventory: {e}")
        return pd.DataFrame()

def save_inventory_data(df):
    """Save inventory data to Excel"""
    try:
        df.to_excel(INVENTORY_FILE, index=False)
        return True
    except Exception as e:
        print(f"Error saving inventory: {e}")
        return False

def get_users_data():
    """Read and return users data from Excel"""
    try:
        df = pd.read_excel(USERS_FILE)
        df = df.fillna('')
        return df
    except Exception as e:
        print(f"Error reading users: {e}")
        return pd.DataFrame()

def save_users_data(df):
    """Save users data to Excel"""
    try:
        df.to_excel(USERS_FILE, index=False)
        return True
    except Exception as e:
        print(f"Error saving users: {e}")
        return False

def get_replacement_parts_data():
    """Read and return replacement parts data from Excel"""
    try:
        df = pd.read_excel(REPLACEMENT_PARTS_FILE)
        df = df.fillna('')
        return df
    except Exception as e:
        print(f"Error reading replacement parts: {e}")
        return pd.DataFrame()

def save_replacement_parts_data(df):
    """Save replacement parts data to Excel"""
    try:
        df.to_excel(REPLACEMENT_PARTS_FILE, index=False)
        return True
    except Exception as e:
        print(f"Error saving replacement parts: {e}")
        return False

def get_dashboard_stats():
    """Calculate dashboard statistics"""
    df = get_inventory_data()
    if df.empty:
        return {
            'total': 0, 'active': 0, 'repair': 0, 
            'retired': 0, 'available': 0, 'recent': []
        }
    
    stats = {
        'total': len(df),
        'active': len(df[df['Status'] == 'Active']),
        'repair': len(df[df['Status'] == 'In Repair']),
        'retired': len(df[df['Status'] == 'Retired']),
        'available': len(df[df['Status'] == 'Available']),
        'recent': []
    }
    
    # Get recent additions (last 5)
    if len(df) > 0:
        recent_df = df.tail(5).to_dict('records')
        stats['recent'] = recent_df
    
    return stats

def check_warranty_expiry(df):
    """Check for warranties expiring within 30 days"""
    expiring = []
    today = datetime.now()
    
    for index, row in df.iterrows():
        if row['Warranty Expiry Date'] != '':
            try:
                expiry_date = pd.to_datetime(row['Warranty Expiry Date'])
                days_until_expiry = (expiry_date - today).days
                if 0 <= days_until_expiry <= 30:
                    expiring.append({
                        'asset_id': row['Asset Tag/ID'],
                        'model': row['Model'],
                        'days': days_until_expiry
                    })
            except:
                pass
    
    return expiring

# Routes
@app.route('/')
def index():
    """Redirect to login or dashboard"""
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User login page"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        users_df = get_users_data()
        user = users_df[users_df['Username'] == username]
        
        if not user.empty:
            user_data = user.iloc[0]
            if check_password_hash(user_data['Password'], password):
                session['user_id'] = username
                session['role'] = user_data['Role']
                session['full_name'] = user_data['Full Name']
                flash(f'Welcome back, {user_data["Full Name"]}!', 'success')
                return redirect(url_for('dashboard'))
        
        flash('Invalid username or password.', 'danger')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Log out user"""
    session.clear()
    flash('You have been logged out successfully.', 'info')
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
@admin_required
def register():
    """Admin can create new user accounts"""
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        role = request.form.get('role')
        full_name = request.form.get('full_name')
        email = request.form.get('email')
        
        users_df = get_users_data()
        
        # Check if username already exists
        if username in users_df['Username'].values:
            flash('Username already exists!', 'danger')
            return redirect(url_for('register'))
        
        # Add new user
        hashed_password = generate_password_hash(password)
        new_user = pd.DataFrame([{
            'Username': username,
            'Password': hashed_password,
            'Role': role,
            'Full Name': full_name,
            'Email': email
        }])
        
        users_df = pd.concat([users_df, new_user], ignore_index=True)
        
        if save_users_data(users_df):
            flash(f'User {username} created successfully!', 'success')
            return redirect(url_for('manage_users'))
        else:
            flash('Error creating user.', 'danger')
    
    return render_template('register.html')

@app.route('/manage-users')
@admin_required
def manage_users():
    """Admin can view and manage all users"""
    users_df = get_users_data()
    users = users_df.to_dict('records')
    return render_template('manage_users.html', users=users)

@app.route('/delete-user/<username>')
@admin_required
def delete_user(username):
    """Admin can delete users (except themselves)"""
    if username == session.get('user_id'):
        flash('You cannot delete your own account!', 'danger')
        return redirect(url_for('manage_users'))
    
    users_df = get_users_data()
    users_df = users_df[users_df['Username'] != username]
    
    if save_users_data(users_df):
        flash(f'User {username} deleted successfully!', 'success')
    else:
        flash('Error deleting user.', 'danger')
    
    return redirect(url_for('manage_users'))

@app.route('/dashboard')
@login_required
def dashboard():
    """Main dashboard with statistics"""
    stats = get_dashboard_stats()
    df = get_inventory_data()
    expiring_warranties = check_warranty_expiry(df)
    
    return render_template('dashboard.html', 
                         stats=stats, 
                         expiring=expiring_warranties)

@app.route('/inventory')
@login_required
def inventory():
    """View all computers in inventory"""
    df = get_inventory_data()
    computers = df.to_dict('records')
    
    # Get unique values for filters
    departments = df['Department'].unique().tolist() if not df.empty else []
    statuses = ['Active', 'In Repair', 'Retired', 'Available']
    locations = df['Location'].unique().tolist() if not df.empty else []
    
    return render_template('inventory.html', 
                         computers=computers,
                         departments=departments,
                         statuses=statuses,
                         locations=locations)

@app.route('/add-computer', methods=['GET', 'POST'])
@admin_required
def add_computer():
    """Add new computer to inventory"""
    if request.method == 'POST':
        df = get_inventory_data()
        
        # Check if Asset Tag already exists
        asset_tag = request.form.get('asset_tag')
        if not df.empty and asset_tag in df['Asset Tag/ID'].values:
            flash('Asset Tag/ID already exists!', 'danger')
            return redirect(url_for('add_computer'))
        
        # Create new computer record
        new_computer = {
            'Asset Tag/ID': asset_tag,
            'Serial Number': request.form.get('serial_number'),
            'Specification': request.form.get('specification'),
            'Modified Specification': '',
            'Assigned To': request.form.get('assigned_to'),
            'Department': request.form.get('department'),
            'Location': request.form.get('location'),
            'Status': request.form.get('status'),
            'Notes': request.form.get('notes', '')
        }
        
        new_df = pd.DataFrame([new_computer])
        df = pd.concat([df, new_df], ignore_index=True)
        
        if save_inventory_data(df):
            flash('Computer added successfully!', 'success')
            return redirect(url_for('inventory'))
        else:
            flash('Error adding computer.', 'danger')
    
    return render_template('add_computer.html')

@app.route('/edit-computer/<asset_id>', methods=['GET', 'POST'])
@admin_required
def edit_computer(asset_id):
    """Edit computer details"""
    df = get_inventory_data()
    
    if request.method == 'POST':
        # Update computer record
        mask = df['Asset Tag/ID'] == asset_id
        df.loc[mask, 'Serial Number'] = request.form.get('serial_number')
        df.loc[mask, 'Specification'] = request.form.get('specification')
        df.loc[mask, 'Assigned To'] = request.form.get('assigned_to')
        df.loc[mask, 'Department'] = request.form.get('department')
        df.loc[mask, 'Location'] = request.form.get('location')
        df.loc[mask, 'Status'] = request.form.get('status')
        df.loc[mask, 'Notes'] = request.form.get('notes')
        
        if save_inventory_data(df):
            flash('Computer updated successfully!', 'success')
            return redirect(url_for('inventory'))
        else:
            flash('Error updating computer.', 'danger')
    
    # Get computer data for form
    computer = df[df['Asset Tag/ID'] == asset_id].iloc[0].to_dict()
    return render_template('edit_computer.html', computer=computer)

@app.route('/delete-computer/<asset_id>', methods=['GET', 'POST'])
@admin_required
def delete_computer(asset_id):
    """Admin can delete computers"""
    try:
        df = get_inventory_data()
        initial_count = len(df)
        df = df[df['Asset Tag/ID'] != asset_id]
        
        if len(df) < initial_count:
            if save_inventory_data(df):
                if request.method == 'POST':
                    return jsonify({'success': True, 'message': 'Computer deleted successfully'})
                flash('Computer deleted successfully!', 'success')
            else:
                if request.method == 'POST':
                    return jsonify({'success': False, 'message': 'Error saving data'}), 500
                flash('Error deleting computer.', 'danger')
        else:
            if request.method == 'POST':
                return jsonify({'success': False, 'message': 'Computer not found'}), 404
            flash('Computer not found.', 'warning')
        
        return redirect(url_for('inventory'))
    except Exception as e:
        if request.method == 'POST':
            return jsonify({'success': False, 'message': str(e)}), 500
        flash(f'Error: {str(e)}', 'danger')
        return redirect(url_for('inventory'))

@app.route('/replacement-parts')
@login_required
def replacement_parts():
    """View replacement parts records and computer inventory"""
    df_parts = get_replacement_parts_data()
    parts = df_parts.to_dict('records')
    
    # Get computer inventory for unified view
    df_inv = get_inventory_data()
    inventory = df_inv.to_dict('records')
    computers = df_inv['Asset Tag/ID'].tolist() if not df_inv.empty else []
    
    return render_template('replacement_parts.html', parts=parts, inventory=inventory, computers=computers)

@app.route('/add-replacement-part', methods=['GET', 'POST'])
@admin_required
def add_replacement_part():
    """Admin can add new replacement part records"""
    if request.method == 'POST':
        df = get_replacement_parts_data()
        
        new_part = {
            'Date': request.form.get('date'),
            'Replacement Parts': request.form.get('parts'),
            'Date Purchase': request.form.get('date_purchase'),
            'Approval': request.form.get('approval'),
            'I.T. Name': request.form.get('it_name'),
            'Remarks': request.form.get('remarks'),
            'Other Concern/Troubleshoot': request.form.get('concern')
        }
        
        new_df = pd.DataFrame([new_part])
        df = pd.concat([df, new_df], ignore_index=True)
        
        if save_replacement_parts_data(df):
            flash('Replacement part record added successfully!', 'success')
            return redirect(url_for('replacement_parts'))
        else:
            flash('Error adding replacement part.', 'danger')
    
    return render_template('add_replacement_part.html')

@app.route('/edit-replacement-part/<int:index>', methods=['GET', 'POST'])
@admin_required
def edit_replacement_part(index):
    """Admin can edit replacement part records"""
    df = get_replacement_parts_data()
    
    if request.method == 'POST':
        df.loc[index, 'Date'] = request.form.get('date')
        df.loc[index, 'Replacement Parts'] = request.form.get('parts')
        df.loc[index, 'Date Purchase'] = request.form.get('date_purchase')
        df.loc[index, 'Approval'] = request.form.get('approval')
        df.loc[index, 'I.T. Name'] = request.form.get('it_name')
        df.loc[index, 'Remarks'] = request.form.get('remarks')
        df.loc[index, 'Other Concern/Troubleshoot'] = request.form.get('concern')
        
        if save_replacement_parts_data(df):
            flash('Replacement part record updated successfully!', 'success')
            return redirect(url_for('replacement_parts'))
        else:
            flash('Error updating replacement part.', 'danger')
    
    part = df.iloc[index].to_dict()
    part['index'] = index
    return render_template('edit_replacement_part.html', part=part)

@app.route('/delete-replacement-part/<int:index>')
@admin_required
def delete_replacement_part(index):
    """Admin can delete replacement part records"""
    df = get_replacement_parts_data()
    df = df.drop(index).reset_index(drop=True)
    
    if save_replacement_parts_data(df):
        flash('Replacement part record deleted successfully!', 'success')
    else:
        flash('Error deleting replacement part.', 'danger')
    
    return redirect(url_for('replacement_parts'))

@app.route('/update-replacement-part-cell', methods=['POST'])
@admin_required
def update_replacement_part_cell():
    """AJAX endpoint to update a single cell in replacement parts"""
    try:
        index = int(request.form.get('index'))
        field = request.form.get('field')
        value = request.form.get('value')
        
        df = get_replacement_parts_data()
        
        # Map field names to column names
        field_mapping = {
            'asset_id': 'Asset Tag/ID',
            'date': 'Date',
            'parts': 'Replacement Parts',
            'date_purchase': 'Date Purchase',
            'approval': 'Approval',
            'it_name': 'I.T. Name',
            'remarks': 'Remarks',
            'concern': 'Other Concern/Troubleshoot'
        }
        
        column_name = field_mapping.get(field)
        if column_name and index < len(df):
            df.loc[index, column_name] = value
            
            if save_replacement_parts_data(df):
                return jsonify({'success': True, 'message': 'Cell updated successfully'})
            else:
                return jsonify({'success': False, 'message': 'Failed to save data'}), 500
        else:
            return jsonify({'success': False, 'message': 'Invalid field or index'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/add-replacement-part-ajax', methods=['POST'])
@admin_required
def add_replacement_part_ajax():
    """AJAX endpoint to add a new replacement part row"""
    try:
        df = get_replacement_parts_data()
        
        new_part = {
            'Asset Tag/ID': request.form.get('asset_id', ''),
            'Date': request.form.get('date', ''),
            'Replacement Parts': request.form.get('parts', ''),
            'Date Purchase': request.form.get('date_purchase', ''),
            'Approval': request.form.get('approval', ''),
            'I.T. Name': request.form.get('it_name', ''),
            'Remarks': request.form.get('remarks', ''),
            'Other Concern/Troubleshoot': request.form.get('concern', '')
        }
        
        new_df = pd.DataFrame([new_part])
        df = pd.concat([df, new_df], ignore_index=True)
        
        if save_replacement_parts_data(df):
            return jsonify({'success': True, 'message': 'Row added successfully'})
        else:
            return jsonify({'success': False, 'message': 'Failed to save data'}), 500
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/update-inventory-spec', methods=['POST'])
@admin_required
def update_inventory_spec():
    """Update computer specification from replacement parts"""
    try:
        asset_id = request.form.get('asset_id')
        specification = request.form.get('specification')
        
        df = get_inventory_data()
        
        if asset_id and asset_id in df['Asset Tag/ID'].values:
            mask = df['Asset Tag/ID'] == asset_id
            current_spec = df.loc[mask, 'Specification'].iloc[0]
            
            # Append to notes instead of replacing
            current_notes = df.loc[mask, 'Notes'].iloc[0]
            if pd.isna(current_notes) or current_notes == '':
                current_notes = ''
            
            # Add replacement history to notes
            from datetime import datetime
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')
            replacement_note = f"\n[{timestamp}] Replacement: {specification}"
            df.loc[mask, 'Notes'] = current_notes + replacement_note
            
            if save_inventory_data(df):
                return jsonify({'success': True, 'message': 'Specification updated'})
            else:
                return jsonify({'success': False, 'message': 'Failed to save'}), 500
        else:
            return jsonify({'success': False, 'message': 'Computer not found'}), 404
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500

@app.route('/update-inventory-cell', methods=['POST'])
@admin_required
def update_inventory_cell():
    """AJAX endpoint to update a single cell in computer inventory"""
    try:
        asset_id = request.form.get('asset_id')
        field = request.form.get('field')
        value = request.form.get('value')
        
        df = get_inventory_data()
        
        # Map field names to column names
        field_mapping = {
            'specification': 'Specification',
            'modified_spec': 'Modified Specification',
            'assigned_to': 'Assigned To',
            'department': 'Department',
            'location': 'Location',
            'notes': 'Notes'
        }
        
        column_name = field_mapping.get(field)
        if column_name and asset_id in df['Asset Tag/ID'].values:
            mask = df['Asset Tag/ID'] == asset_id
            df.loc[mask, column_name] = value
            
            if save_inventory_data(df):
                return jsonify({'success': True, 'message': 'Cell updated successfully'})
            else:
                return jsonify({'success': False, 'message': 'Failed to save data'}), 500
        else:
            return jsonify({'success': False, 'message': 'Invalid field or computer not found'}), 400
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500



@app.route('/export-inventory')
@login_required
def export_inventory():
    """Export inventory to Excel file"""
    df = get_inventory_data()
    
    # Create a BytesIO object
    output = io.BytesIO()
    
    # Create Excel writer
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Inventory')
        
        # Format the worksheet
        worksheet = writer.sheets['Inventory']
        
        # Style header row
        for cell in worksheet[1]:
            cell.font = Font(bold=True, color='FFFFFF')
            cell.fill = PatternFill(start_color='366092', end_color='366092', fill_type='solid')
            cell.alignment = Alignment(horizontal='center')
    
    output.seek(0)
    
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=f'inventory_export_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
    )

@app.route('/export-replacement-parts')
@login_required
def export_replacement_parts():
    """Export replacement parts to Excel file"""
    df = get_replacement_parts_data()
    
    output = io.BytesIO()
    
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df.to_excel(writer, index=False, sheet_name='Replacement Parts')
        
        worksheet = writer.sheets['Replacement Parts']
        
        for cell in worksheet[1]:
            cell.font = Font(bold=True, color='FFFFFF')
            cell.fill = PatternFill(start_color='366092', end_color='366092', fill_type='solid')
            cell.alignment = Alignment(horizontal='center')
    
    output.seek(0)
    
    return send_file(
        output,
        mimetype='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        as_attachment=True,
        download_name=f'replacement_parts_export_{datetime.now().strftime("%Y%m%d_%H%M%S")}.xlsx'
    )

@app.route('/backup')
@admin_required
def backup():
    """Create backup of all database files"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    try:
        # Backup inventory
        df_inv = get_inventory_data()
        df_inv.to_excel(f'backup_inventory_{timestamp}.xlsx', index=False)
        
        # Backup replacement parts
        df_parts = get_replacement_parts_data()
        df_parts.to_excel(f'backup_replacement_parts_{timestamp}.xlsx', index=False)
        
        # Backup users
        df_users = get_users_data()
        df_users.to_excel(f'backup_users_{timestamp}.xlsx', index=False)
        
        flash(f'Backup created successfully with timestamp {timestamp}!', 'success')
    except Exception as e:
        flash(f'Error creating backup: {str(e)}', 'danger')
    
    return redirect(url_for('dashboard'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)


