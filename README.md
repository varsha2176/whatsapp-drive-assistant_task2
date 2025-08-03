# WhatsApp Google Drive Assistant

A powerful n8n workflow that enables WhatsApp users to interact with Google Drive through simple text commands. Users can list files, delete documents, move files between folders, and get AI-powered summaries of document contents.

## 🌟 Features

- **WhatsApp Integration**: Uses Twilio WhatsApp API for seamless messaging
- **Google Drive Operations**: List, delete, move, and summarize files
- **AI-Powered Summaries**: OpenAI GPT-4o generates concise document summaries
- **Security Features**: Confirmation required for deletions, audit logging
- **Easy Deployment**: Docker-based setup with comprehensive documentation

## 📋 Prerequisites

- Docker and Docker Compose
- Twilio account with WhatsApp API access
- Google Cloud Platform account
- OpenAI API key
- Domain with SSL certificate (for production)

## 🚀 Quick Start

### 1. Clone and Setup

\`\`\`bash
git clone <repository-url>
cd whatsapp-drive-assistant
chmod +x scripts/*.sh
./scripts/setup.sh
\`\`\`

### 2. Configure Environment

Copy \`.env.sample\` to \`.env\` and fill in your credentials:

\`\`\`bash
cp .env.sample .env
# Edit .env with your actual credentials
\`\`\`

### 3. Google Drive API Setup

\`\`\`bash
# Install Python dependencies
pip install google-auth google-auth-oauthlib google-auth-httplib2 google-api-python-client

# Run setup script
python scripts/setup_google_credentials.py
\`\`\`

### 4. Twilio WhatsApp Configuration

1. Create a Twilio account at https://twilio.com
2. Set up WhatsApp Sandbox or get approved for WhatsApp Business API
3. Configure webhook URL: \`https://your-domain.com/webhook/whatsapp-webhook\`
4. Add your Twilio credentials to \`.env\`

### 5. Start the Application

\`\`\`bash
docker-compose up -d
\`\`\`

Access n8n at http://localhost:5678 (admin/your_password)

## 📱 WhatsApp Commands

### Available Commands

| Command | Description | Example |
|---------|-------------|---------|
| \`HELP\` | Show available commands | \`HELP\` |
| \`LIST /folder\` | List files in folder | \`LIST /ProjectX\` |
| \`DELETE /path/file CONFIRM\` | Delete file (requires CONFIRM) | \`DELETE /ProjectX/old.pdf CONFIRM\` |
| \`MOVE /source /target\` | Move file to new location | \`MOVE /ProjectX/report.pdf /Archive/\` |
| \`SUMMARY /folder\` | Get AI summary of documents | \`SUMMARY /ProjectX\` |

### Command Examples

\`\`\`
📱 User: LIST /ProjectX
🤖 Bot: 📁 Files in /ProjectX:
       1. project-proposal.pdf (245KB)
       2. meeting-notes.docx (89KB)
       3. budget-analysis.xlsx (156KB)

📱 User: SUMMARY /ProjectX
🤖 Bot: 📄 Summary for /ProjectX:
       
       project-proposal.pdf:
       • Proposes new mobile app development
       • Budget estimate: $50,000
       • Timeline: 6 months
       
       meeting-notes.docx:
       • Weekly team meeting summary
       • Key decisions on UI/UX design
       • Next milestone: prototype completion
\`\`\`

## 🔧 Configuration

### Folder Mappings

Edit the \`resolve-path\` node in the workflow to map your folder structure:

\`\`\`javascript
const folderMappings = {
  '/ProjectX': '1ABC123_ProjectX_FolderID',
  '/Archive': '1DEF456_Archive_FolderID',
  '/Documents': '1GHI789_Documents_FolderID'
};
\`\`\`

### Security Settings

- **Deletion Confirmation**: All DELETE commands require \`CONFIRM\` keyword
- **Audit Logging**: All actions logged to Google Sheets
- **OAuth Scopes**: Limited to necessary Google Drive permissions
- **Webhook Security**: Consider adding authentication headers

## 🏗️ Architecture

### Workflow Components

1. **WhatsApp Webhook**: Receives incoming messages
2. **Command Parser**: Extracts and validates commands
3. **Path Resolver**: Maps folder paths to Google Drive IDs
4. **Google Drive Operations**: Performs file operations
5. **AI Summarization**: Generates document summaries
6. **Response Formatter**: Creates user-friendly responses
7. **Audit Logger**: Records all activities
8. **WhatsApp Sender**: Sends responses back to user

### Data Flow

\`\`\`
WhatsApp Message → Webhook → Parse Command → Route Command
                                              ↓
Audit Log ← Format Response ← Google Drive Operations
    ↓                              ↓
Send WhatsApp Response ← AI Summarization (if needed)
\`\`\`

## 🔒 Security Considerations

### Best Practices Implemented

- **Confirmation for Destructive Operations**: DELETE requires explicit confirmation
- **Audit Trail**: Complete logging of all operations
- **Limited Scope**: OAuth permissions restricted to necessary scopes
- **Input Validation**: Command parsing with error handling
- **Rate Limiting**: Consider implementing rate limits for production

### Additional Security Measures

For production deployment:

1. **Webhook Authentication**: Add signature verification
2. **User Whitelist**: Restrict access to authorized phone numbers
3. **SSL/TLS**: Use HTTPS for all communications
4. **Environment Variables**: Never commit secrets to version control
5. **Regular Audits**: Monitor audit logs for suspicious activity

## 🚀 Deployment

### Development

\`\`\`bash
docker-compose up -d
\`\`\`

### Production

1. **Domain Setup**: Configure your domain with SSL certificate
2. **Environment Variables**: Set production values in \`.env\`
3. **Reverse Proxy**: Use nginx configuration provided
4. **Monitoring**: Set up logging and monitoring
5. **Backups**: Regular backup of n8n data and configurations

### Docker Deployment

\`\`\`bash
# Build and deploy
docker-compose -f docker-compose.prod.yml up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f n8n
\`\`\`

## 🧪 Testing

### Manual Testing

\`\`\`bash
# Test webhook endpoint
./scripts/test-webhook.sh

# Test individual commands
curl -X POST "http://localhost:5678/webhook/whatsapp-webhook" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "Body=HELP&From=whatsapp:+1234567890&MessageSid=test123"
\`\`\`

### WhatsApp Testing

1. Send \`HELP\` to your WhatsApp number
2. Try \`LIST /\` to list root folder files
3. Test \`SUMMARY /folder\` with documents
4. Verify audit logging in Google Sheets

## 📊 Monitoring

### Audit Logging

All operations are logged to Google Sheets with:
- Message ID and timestamp
- User phone number
- Command executed
- File paths involved
- Operation status

### n8n Monitoring

- Execution history in n8n interface
- Error notifications via email/Slack
- Performance metrics and timing

## 🔧 Troubleshooting

### Common Issues

**Webhook not receiving messages:**
- Check Twilio webhook URL configuration
- Verify n8n is accessible from internet
- Check firewall and port settings

**Google Drive authentication errors:**
- Refresh OAuth tokens
- Verify API permissions
- Check service account configuration

**AI summarization failures:**
- Verify OpenAI API key
- Check rate limits and quotas
- Ensure document format is supported

**File operations failing:**
- Check folder ID mappings
- Verify Google Drive permissions
- Ensure files exist and are accessible

### Debug Mode

Enable debug logging in n8n:

\`\`\`bash
docker-compose exec n8n n8n start --tunnel --log-level debug
\`\`\`

## 🛠️ Customization

### Adding New Commands

1. Update command parser in \`Parse Command\` node
2. Add new route in \`Route Command\` switch
3. Implement operation logic
4. Update response formatter
5. Add to help text

### Custom AI Prompts

Modify the AI summarization prompt in the \`AI Summarize\` node:

\`\`\`javascript
const customPrompt = \`
Analyze this document and provide:
1. Main topic (1 sentence)
2. Key points (3-5 bullets)
3. Action items (if any)

Document: \${fileName}
Content: \${content}
\`;
\`\`\`

### Integration Extensions

- **Slack Integration**: Send notifications to Slack channels
- **Email Alerts**: Email summaries to stakeholders
- **Database Logging**: Store audit logs in database
- **File Conversion**: Convert between document formats
- **OCR Processing**: Extract text from images

## 📚 API Reference

### Webhook Payload

\`\`\`json
{
  "Body": "LIST /ProjectX",
  "From": "whatsapp:+1234567890",
  "MessageSid": "SM1234567890abcdef",
  "AccountSid": "AC1234567890abcdef",
  "To": "whatsapp:+14155238886"
}
\`\`\`

### Response Format

\`\`\`json
{
  "command": "LIST",
  "path": "/ProjectX",
  "files": [
    {
      "id": "1BxiMVs0XRA5nFMdKvBdBZjgmUUqptlbs74OgvE2upms",
      "name": "document.pdf",
      "mimeType": "application/pdf",
      "size": 245760
    }
  ],
  "responseMessage": "📁 Files in /ProjectX:\n\n1. document.pdf (240KB)"
}
\`\`\`

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

### Development Setup

\`\`\`bash
# Clone repository
git clone <your-fork-url>
cd whatsapp-drive-assistant

# Set up development environment
cp .env.sample .env.dev
# Edit .env.dev with development credentials

# Start development environment
docker-compose -f docker-compose.dev.yml up -d
\`\`\`

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- n8n team for the excellent automation platform
- Twilio for WhatsApp API integration
- Google for Drive and Sheets APIs
- OpenAI for AI summarization capabilities

## 📞 Support

- **Documentation**: Check this README and inline comments
- **Issues**: Create GitHub issues for bugs and feature requests
- **Community**: Join n8n community forums
- **Commercial Support**: Contact for enterprise support options

---

**Built with ❤️ using n8n, Docker, and modern APIs**
\`\`\`
