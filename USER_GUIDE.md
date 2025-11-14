# IT Inventory Management System - User Guide

## Table of Contents
1. [Getting Started](#getting-started)
2. [Login and Authentication](#login-and-authentication)
3. [Dashboard Overview](#dashboard-overview)
4. [Computer Inventory Management](#computer-inventory-management)
5. [Replacement Parts Management](#replacement-parts-management)
6. [User Management](#user-management)
7. [Data Export and Backup](#data-export-and-backup)
8. [Tips and Best Practices](#tips-and-best-practices)

---

## Getting Started

### First Time Setup

1. **Run Installation**
   - Double-click `install.bat` to automatically install all required packages
   - Wait for the installation to complete

2. **Start Application**
   - Double-click `start_app.bat` to start the server
   - Your default web browser should open automatically
   - If not, manually navigate to `http://localhost:5000`

3. **First Login**
   - Use the default admin credentials:
     - Username: `admin`
     - Password: `admin123`
   - **Important**: Create a new admin account and change the default password

---

## Login and Authentication

### Login Process
1. Open the application in your web browser
2. Enter your username and password
3. Click the "Login" button
4. You'll be redirected to the dashboard

### User Roles

#### Administrator (Admin)
- Full access to all features
- Can add, edit, and delete computers
- Can manage replacement parts
- Can create and manage user accounts
- Can export data and create backups

#### User (Read-Only)
- Can view computer inventory
- Can view replacement parts records
- Can search and filter data
- Can export reports
- Cannot modify any data

### Logout
- Click your name in the top-right corner
- Select "Logout" from the dropdown menu

---

## Dashboard Overview

The dashboard is your central hub for monitoring your IT inventory.

### Statistics Cards
- **Total Computers**: Shows the total number of computers in inventory
- **Active**: Computers currently in use
- **In Repair**: Computers being serviced
- **Available**: Computers ready for deployment
- **Retired**: Computers no longer in service

### Warranty Alerts
- Displays computers with warranties expiring within 30 days
- Shown in a yellow warning box at the top of the dashboard
- Lists Asset ID, Model, and days until expiration

### Recent Additions
- Shows the last 5 computers added to inventory
- Quick overview of recent inventory changes

### Quick Actions
- Fast access buttons to common tasks
- Add computers, parts, create users, view records, and export data

---

## Computer Inventory Management

### Viewing Inventory

1. **Navigate to Inventory**
   - Click "Computers" in the navigation bar
   - View all computers in a sortable table

2. **Search Functionality**
   - Use the search box to find computers by any field
   - Search is real-time (no need to press Enter)
   - Searches across all columns simultaneously

3. **Filtering**
   - **Status Filter**: Active, In Repair, Retired, Available
   - **Department Filter**: Filter by specific department
   - **Location Filter**: Filter by office location
   - Click "Clear" to reset all filters

4. **Sorting**
   - Click any column header to sort
   - Click again to reverse sort order
   - Useful for organizing by date, name, or status

### Adding a Computer (Admin Only)

1. **Access Add Form**
   - Click "Add Computer" button on dashboard or inventory page
   
2. **Required Fields** (marked with *)
   - Asset Tag/ID (must be unique)
   - Brand/Manufacturer
   - Model
   - Serial Number
   - Status

3. **Optional Fields**
   - Processor
   - RAM (GB)
   - Storage
   - Operating System
   - Purchase Date
   - Warranty Expiry Date
   - Assigned To (employee name)
   - Department
   - Location
   - Notes

4. **Auto-fill Suggestions**
   - Start typing in certain fields to see suggestions
   - Common brands, processors, and configurations available
   - Helps maintain consistency in data entry

5. **Save**
   - Click "Save Computer" when done
   - You'll be redirected to the inventory page
   - Success message confirms the addition

### Editing a Computer (Admin Only)

1. **Locate Computer**
   - Find the computer in the inventory table
   - Use search/filter if needed

2. **Click Edit Icon**
   - Click the blue edit (pencil) icon in the Actions column

3. **Modify Fields**
   - Update any field except Asset Tag/ID
   - Asset Tag/ID is locked (unique identifier)

4. **Save Changes**
   - Click "Update Computer"
   - Confirmation message appears

### Deleting a Computer (Admin Only)

1. **Locate Computer**
   - Find the computer you want to delete

2. **Click Delete Icon**
   - Click the red delete (trash) icon
   
3. **Confirm Deletion**
   - Browser will ask for confirmation
   - Click "OK" to confirm or "Cancel" to abort

4. **Permanent Deletion**
   - Once confirmed, the computer is removed
   - Consider exporting data regularly for backup

---

## Replacement Parts Management

### Viewing Replacement Parts

1. **Navigate to Replacement Parts**
   - Click "Replacement Parts" in the navigation bar

2. **Table View**
   - See all service records and parts replacements
   - Sortable by any column

3. **Search**
   - Use search box to find specific parts or services
   - Search across all fields

### Adding a Replacement Part Record (Admin Only)

1. **Click "Add Record"**
   - Button available on replacement parts page

2. **Required Fields**
   - Date (service date)
   - Replacement Parts (description)
   - I.T. Name (technician who performed service)

3. **Optional Fields**
   - Date Purchase
   - Approval (status or approver name)
   - Remarks
   - Other Concern/Troubleshoot

4. **Best Practices**
   - Be detailed in part descriptions
   - Include part numbers when available
   - Document all troubleshooting steps
   - Note any follow-up required

5. **Save**
   - Click "Save Record"
   - Redirects to parts list with confirmation

### Editing a Replacement Part Record (Admin Only)

1. **Find Record**
   - Locate the record in the table

2. **Click Edit Icon**
   - Click the blue edit icon

3. **Modify Information**
   - Update any fields as needed

4. **Update Record**
   - Click "Update Record" to save

### Deleting a Replacement Part Record (Admin Only)

1. **Locate Record**
   - Find the record to delete

2. **Click Delete Icon**
   - Click red trash icon

3. **Confirm**
   - Confirm deletion when prompted

---

## User Management

*Note: User management is only available to administrators.*

### Viewing Users

1. **Navigate to Users**
   - Click "Users" in the navigation bar

2. **User List**
   - See all user accounts
   - View username, full name, email, and role
   - Current user is indicated (cannot delete yourself)

### Creating a User Account

1. **Click "Create User"**
   - Button on user management page or dashboard

2. **Enter User Details**
   - Username (must be unique)
   - Full Name
   - Email
   - Password (minimum 6 characters)
   - Confirm Password
   - Role (Admin or User)

3. **Role Selection**
   - **Admin**: Full access to all features
   - **User**: Read-only access

4. **Create Account**
   - Click "Create User"
   - New user can now log in with provided credentials

### Deleting a User Account

1. **Navigate to Users**
   - View user list

2. **Click Delete Icon**
   - Click red trash icon next to user
   - Cannot delete your own account

3. **Confirm Deletion**
   - Confirm when prompted
   - User will no longer be able to log in

---

## Data Export and Backup

### Exporting Inventory to Excel

1. **Navigate to Inventory**
   - Go to Computers page

2. **Click Export**
   - Click "Export" button (green with Excel icon)

3. **Download File**
   - Excel file downloads automatically
   - Filename includes timestamp
   - Example: `inventory_export_20251114_143022.xlsx`

4. **Open in Excel**
   - Open with Microsoft Excel or compatible software
   - All current inventory data included
   - Professional formatting applied

### Exporting Replacement Parts

1. **Navigate to Replacement Parts**

2. **Click Export**
   - Click "Export" button

3. **Download**
   - Excel file downloads with timestamp
   - All parts records included

### Creating System Backup (Admin Only)

1. **Access Backup**
   - Click your name (top-right corner)
   - Select "Backup Data"

2. **Backup Process**
   - Creates copies of all three databases:
     - inventory.xlsx → backup_inventory_[timestamp].xlsx
     - users.xlsx → backup_users_[timestamp].xlsx
     - replacement_parts.xlsx → backup_replacement_parts_[timestamp].xlsx

3. **Backup Location**
   - Files saved in project root directory
   - Timestamped for easy identification

4. **When to Backup**
   - Before bulk imports or deletions
   - Before system updates
   - Weekly/monthly for routine backup
   - Before training new administrators

---

## Tips and Best Practices

### Asset Tag Naming Convention
```
Recommended formats:
- PC-001, PC-002, PC-003 (for desktops)
- LT-001, LT-002, LT-003 (for laptops)
- SV-001, SV-002 (for servers)

Benefits:
- Easy to sort and search
- Professional appearance
- Clear categorization
```

### Warranty Management
- Update warranty dates immediately upon purchase
- Check dashboard regularly for expiration alerts
- Plan renewals 30+ days in advance
- Export warranty report monthly

### Data Entry Consistency
- Use title case for names: "John Smith" not "john smith"
- Standardize department names: "IT" not "I.T." or "Information Technology"
- Be consistent with date formats
- Use full model names: "OptiPlex 7090" not "7090"

### Search Tips
- Use partial matches: "Dell" finds all Dell computers
- Search by serial number for specific device
- Filter + search for precise results
- Case insensitive search

### Regular Maintenance Tasks

#### Daily
- Check warranty alerts on dashboard
- Review recent additions

#### Weekly
- Update status of computers in repair
- Add new replacement part records
- Export inventory snapshot

#### Monthly
- Review and update warranty information
- Archive retired equipment records
- Create system backup
- Review user accounts (remove inactive)

#### Quarterly
- Audit physical inventory vs. system
- Update department assignments
- Review and update location information

### Security Best Practices
1. Change default admin password immediately
2. Create unique admin account for each administrator
3. Use strong passwords (8+ characters, mixed case, numbers)
4. Remove user accounts when employees leave
5. Regular backups to prevent data loss
6. Don't share admin credentials
7. Log out when leaving computer unattended

### Performance Tips
- Close Excel files before running application
- Use filters to narrow large datasets
- Export filtered data for specific reports
- Clear browser cache if pages load slowly

### Common Workflows

#### New Employee Setup
1. Search for available computers
2. Filter by status: "Available"
3. Edit selected computer
4. Update "Assigned To" and "Department"
5. Change status to "Active"

#### Computer Repair Process
1. Change status to "In Repair"
2. Update notes with issue description
3. Add replacement part record
4. Document troubleshooting steps
5. After repair, change status back to "Active"

#### Equipment Retirement
1. Edit computer record
2. Change status to "Retired"
3. Add notes with retirement reason
4. Update location to "Storage" or "Disposed"
5. Consider exporting data before deletion

#### Bulk Status Update
1. Export current inventory
2. Update in Excel
3. Note changes in spreadsheet
4. Manually update each record in system
5. Verify changes

---

## Keyboard Shortcuts

| Action | Shortcut |
|--------|----------|
| Focus search box | Click anywhere on search |
| Clear filters | Click "Clear" button |
| Refresh page | F5 |
| Print view | Ctrl + P |
| Zoom in | Ctrl + Plus (+) |
| Zoom out | Ctrl + Minus (-) |

---

## Troubleshooting

### Cannot Save Changes
- Check all required fields are filled
- Ensure Asset Tag is unique
- Verify dates are in correct format
- Check for special characters causing issues

### Search Not Working
- Clear all filters first
- Refresh the page (F5)
- Check spelling
- Try partial search terms

### Export Not Downloading
- Check browser download settings
- Disable pop-up blocker for this site
- Try different browser
- Check disk space

### Slow Performance
- Close unused browser tabs
- Clear browser cache
- Restart application
- Check internet connection

---

## Frequently Asked Questions

**Q: Can I import data from Excel?**
A: Currently, manual entry is required. Bulk import feature planned for future version.

**Q: How many records can the system handle?**
A: System tested with 10,000+ records without performance issues.

**Q: Can multiple users access simultaneously?**
A: Yes, the system supports multiple concurrent users.

**Q: Are changes saved automatically?**
A: No, you must click "Save" or "Update" buttons to save changes.

**Q: Can I undo a deletion?**
A: No, deletions are permanent. Use backups to restore if needed.

**Q: How do I change my password?**
A: Ask an administrator to create a new account with a new password.

**Q: Can I customize the fields?**
A: Field customization requires code changes. Contact IT for modifications.

**Q: Is my data secure?**
A: Data is stored locally in Excel files. Implement standard file security practices.

---

## Getting Help

For additional support:
1. Check README.md for technical details
2. Review QUICK_START_GUIDE.txt for basics
3. Contact IT department for assistance
4. Check application logs for error messages

---

**Last Updated**: November 2025  
**Version**: 1.0.0  
**For**: IT Inventory Management System


