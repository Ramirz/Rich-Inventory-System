# IT Computer Inventory Management System

A comprehensive web-based inventory management system built with Python Flask for tracking computer assets and replacement parts with role-based access control.

## Features

### 🔐 Authentication & Authorization
- Secure login system with password hashing
- Role-based access control (Admin & User roles)
- Admin can create and manage user accounts
- Session management

### 💻 Computer Inventory Management
- **Complete CRUD Operations** (Admin only)
  - Add new computers with detailed specifications
  - Edit existing computer records
  - Delete computers from inventory
  - View all computers with filtering and sorting
  
- **Comprehensive Fields**
  - Asset Tag/ID (unique identifier)
  - Brand/Manufacturer
  - Model & Serial Number
  - Processor, RAM, Storage
  - Operating System
  - Purchase & Warranty Dates
  - Assignment (Employee, Department, Location)
  - Status tracking (Active, In Repair, Retired, Available)
  - Notes field

### 🔧 Replacement Parts Management
- Unified view showing computer inventory with specification tracking
- **Original Specification** (blue background) - Read-only original specs
- **Modified Specification** (yellow background) - Click to edit after replacements
- Track changes to computers after parts replacement or upgrades
- Click any editable cell to update (changes saved automatically)
- **Admin**: Full edit access with inline cell editing and delete capability
- **User**: Read-only access

### 📊 Dashboard
- Real-time statistics
  - Total computers
  - Status breakdown (Active, In Repair, Retired, Available)
- Warranty expiration alerts (30-day warning)
- Recent additions/updates
- Quick action buttons

### 🔍 Search & Filter
- Real-time search across all fields
- Filter by department, status, location
- Sortable table columns
- No page reload required

### 📤 Export & Backup
- Export inventory to Excel
- Export replacement parts records
- Backup all databases with timestamp
- Professional Excel formatting

## Tech Stack

- **Backend**: Python Flask 3.0
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Database**: Excel files (using pandas & openpyxl)
- **Styling**: Custom CSS with responsive design
- **Icons**: Font Awesome 6.0

## Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Setup Steps

1. **Clone or Download** the project to your computer

2. **Open Command Prompt or Terminal** and navigate to the project folder:
   ```bash
   cd "C:\Users\IT\Documents\IT Inventory System"
   ```

3. **Install Required Packages**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**:
   ```bash
   python app.py
   ```

5. **Open Your Browser** and go to:
   ```
   http://localhost:5000
   ```

## Default Login Credentials

**Admin Account:**
- Username: `admin`
- Password: `admin123`

⚠️ **Important**: Change the default admin password after first login by creating a new admin account and deleting the default one.

## User Roles

### 👑 Admin Role
- Full CRUD operations on computer inventory
- Full CRUD operations on replacement parts
- Create and manage user accounts
- Export data and create backups
- Access to all system features

### 👤 User Role
- View computer inventory (read-only)
- View replacement parts records (read-only)
- Cannot add, edit, or delete records
- Cannot manage users

## File Structure

```
IT Inventory System/
├── app.py                          # Main Flask application
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── inventory.xlsx                  # Computer inventory database
├── users.xlsx                      # User accounts database
├── replacement_parts.xlsx          # Replacement parts database
├── templates/                      # HTML templates
│   ├── base.html                  # Base template with navigation
│   ├── login.html                 # Login page
│   ├── dashboard.html             # Dashboard with statistics
│   ├── inventory.html             # Computer inventory list
│   ├── add_computer.html          # Add computer form
│   ├── edit_computer.html         # Edit computer form
│   ├── replacement_parts.html     # Replacement parts list
│   ├── add_replacement_part.html  # Add replacement part form
│   ├── edit_replacement_part.html # Edit replacement part form
│   ├── register.html              # Create user account
│   └── manage_users.html          # User management
└── static/                         # Static files
    ├── css/
    │   └── style.css              # Main stylesheet
    └── js/
        └── script.js              # JavaScript functions
```

## Database Structure

### inventory.xlsx
- Asset Tag/ID (Primary Key)
- Brand/Manufacturer
- Model
- Serial Number
- Processor
- RAM (GB)
- Storage (GB/TB)
- Operating System
- Purchase Date
- Warranty Expiry Date
- Assigned To
- Department
- Location
- Status
- Notes

### replacement_parts.xlsx
- Date (Service Date)
- Replacement Parts (Description)
- Date Purchase
- Approval
- I.T. Name (Technician)
- Remarks
- Other Concern/Troubleshoot

### users.xlsx
- Username (Primary Key)
- Password (Hashed)
- Role (admin/user)
- Full Name
- Email

## Key Features Explained

### Warranty Expiration Alerts
- System automatically checks warranty dates
- Displays alerts for warranties expiring within 30 days
- Highlighted on dashboard for immediate attention

### Search & Filter
- **Search**: Real-time search across all fields without page reload
- **Filters**: Filter by status, department, and location
- **Sorting**: Click column headers to sort ascending/descending

### Data Export
- Export to Excel with professional formatting
- Includes all current data
- Timestamped filenames for organization

### Backup Functionality
- Admin can create complete system backup
- Backs up all three databases (inventory, users, parts)
- Timestamped backup files
- Stored in project root directory

### Form Validation
- Client-side validation for immediate feedback
- Server-side validation for security
- Required fields clearly marked
- Unique constraint on Asset Tag/ID

### Responsive Design
- Works on desktop, tablet, and mobile
- Tables scroll horizontally on small screens
- Touch-friendly buttons and forms
- Print-friendly views

## Security Features

- Password hashing using Werkzeug security
- Session-based authentication
- Role-based access control
- Protected routes with decorators
- SQL injection prevention (using pandas)
- XSS protection through template escaping

## Usage Guide

### For Admins

1. **Adding a Computer**
   - Click "Add Computer" from dashboard or inventory page
   - Fill in required fields (Asset Tag, Brand, Model, Serial Number)
   - Set status and assignment details
   - Click "Save Computer"

2. **Adding Replacement Parts**
   - Navigate to "Replacement Parts"
   - Click "Add Record"
   - Enter service details and parts used
   - Add troubleshooting notes
   - Click "Save Record"

3. **Creating Users**
   - Go to "Users" menu
   - Click "Create User"
   - Enter user details and assign role
   - User receives access credentials

4. **Backup Data**
   - Click on your name in top right
   - Select "Backup Data"
   - Files saved with timestamp in project folder

### For Users

1. **Viewing Inventory**
   - Access "Computers" from navigation
   - Use search bar to find specific computers
   - Apply filters for department, status, or location
   - Click column headers to sort

2. **Viewing Replacement Parts**
   - Navigate to "Replacement Parts"
   - View all service records
   - Use search to find specific parts or services

3. **Exporting Data**
   - Click "Export" button on inventory or parts page
   - Excel file downloads automatically
   - Open with Microsoft Excel or compatible software

## Troubleshooting

### Application won't start
- Ensure Python 3.8+ is installed: `python --version`
- Install dependencies: `pip install -r requirements.txt`
- Check if port 5000 is available

### Can't login
- Use default credentials: admin/admin123
- Check if users.xlsx exists
- Restart the application

### Excel files not saving
- Ensure you have write permissions in the folder
- Close any open Excel files
- Check disk space

### Changes not appearing
- Hard refresh browser: Ctrl+F5 (Windows) or Cmd+Shift+R (Mac)
- Clear browser cache
- Restart the application

## Customization

### Change Port
Edit `app.py`, last line:
```python
app.run(debug=True, host='0.0.0.0', port=5000)  # Change 5000 to desired port
```

### Change Secret Key
Edit `app.py`:
```python
app.secret_key = 'your-secret-key-change-in-production'  # Change this!
```

### Add Custom Departments/Locations
Edit the datalists in `add_computer.html` and `edit_computer.html`

### Modify Colors
Edit `static/css/style.css`, change CSS variables:
```css
:root {
    --primary-color: #366092;  /* Change to your color */
    /* ... other colors ... */
}
```

## Best Practices

1. **Regular Backups**: Create backups before bulk operations
2. **Unique Asset Tags**: Use a consistent naming convention
3. **Update Warranties**: Keep warranty dates current for alerts
4. **User Management**: Remove inactive user accounts
5. **Data Validation**: Double-check entries before saving
6. **Export Regularly**: Keep Excel backups for records

## Support & Maintenance

### Regular Maintenance
- Review and update warranty dates monthly
- Backup data weekly
- Review user accounts quarterly
- Update retired equipment status

### System Updates
- Keep Python and packages updated
- Test updates in development first
- Backup data before major updates

## Browser Compatibility

- ✅ Google Chrome (Recommended)
- ✅ Microsoft Edge
- ✅ Mozilla Firefox
- ✅ Safari
- ⚠️ Internet Explorer (Not recommended)

## Future Enhancements

Potential features for future versions:
- Email notifications for warranty expiration
- Barcode/QR code scanning
- Asset transfer workflow
- Detailed audit logs
- Advanced reporting with charts
- Import from Excel template
- Multi-language support
- Dark mode

## License

This project is provided as-is for internal organizational use.

## Credits

Developed for IT Department Asset Management
Built with Flask, Python, and modern web technologies

---

**Version**: 1.0.0  
**Last Updated**: November 2025  
**Maintained By**: IT Department


