#!/usr/bin/env python3
"""
Google Drive API Setup Helper
This script helps set up Google Drive API credentials for the n8n workflow.
"""

import json
import os
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

# Scopes required for the application
SCOPES = [
    'https://www.googleapis.com/auth/drive',
    'https://www.googleapis.com/auth/spreadsheets'
]

def setup_oauth_credentials():
    """Set up OAuth2 credentials for Google Drive API."""
    print("🔐 Setting up Google Drive OAuth2 credentials...")
    
    # Check if credentials.json exists
    if not os.path.exists('credentials.json'):
        print("❌ credentials.json not found!")
        print("📋 Please download it from Google Cloud Console:")
        print("   1. Go to https://console.cloud.google.com/")
        print("   2. Create a new project or select existing")
        print("   3. Enable Google Drive API and Google Sheets API")
        print("   4. Create OAuth2 credentials")
        print("   5. Download as credentials.json")
        return None
    
    creds = None
    # Check if token.json exists
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    
    # If there are no (valid) credentials available, let the user log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        
        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())
    
    print("✅ OAuth2 credentials configured successfully!")
    
    # Extract client ID and secret for n8n configuration
    with open('credentials.json', 'r') as f:
        client_config = json.load(f)
        client_id = client_config['installed']['client_id']
        client_secret = client_config['installed']['client_secret']
        
        print(f"📋 Add these to your .env file:")
        print(f"GOOGLE_DRIVE_CLIENT_ID={client_id}")
        print(f"GOOGLE_DRIVE_CLIENT_SECRET={client_secret}")
    
    return creds

def create_audit_sheet(creds):
    """Create audit log Google Sheet."""
    print("📊 Creating audit log Google Sheet...")
    
    try:
        service = build('sheets', 'v4', credentials=creds)
        
        # Create a new spreadsheet
        spreadsheet = {
            'properties': {
                'title': 'WhatsApp Drive Assistant Audit Log'
            },
            'sheets': [{
                'properties': {
                    'title': 'Audit Log'
                }
            }]
        }
        
        spreadsheet = service.spreadsheets().create(body=spreadsheet).execute()
        spreadsheet_id = spreadsheet.get('spreadsheetId')
        
        # Add headers
        headers = [
            ['Message ID', 'Timestamp', 'From', 'Command', 'Path', 'Original Message', 'Status']
        ]
        
        service.spreadsheets().values().update(
            spreadsheetId=spreadsheet_id,
            range='Audit Log!A1:G1',
            valueInputOption='RAW',
            body={'values': headers}
        ).execute()
        
        print(f"✅ Audit sheet created: {spreadsheet_id}")
        print(f"📋 Add this to your .env file:")
        print(f"AUDIT_SHEET_ID={spreadsheet_id}")
        
        return spreadsheet_id
        
    except Exception as e:
        print(f"❌ Error creating audit sheet: {e}")
        return None

def main():
    """Main setup function."""
    print("🚀 Google Drive API Setup for WhatsApp Drive Assistant")
    print("=" * 60)
    
    # Setup OAuth credentials
    creds = setup_oauth_credentials()
    if not creds:
        return
    
    # Create audit sheet
    create_audit_sheet(creds)
    
    print("\n✅ Setup completed!")
    print("📋 Next steps:")
    print("1. Update your .env file with the provided values")
    print("2. Configure folder mappings in the n8n workflow")
    print("3. Set up Twilio WhatsApp webhook")
    print("4. Test the workflow")

if __name__ == "__main__":
    main()
