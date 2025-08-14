# Moder API Testing Interface

A futuristic, neon-themed API testing interface built with FastAPI and modern web technologies. This application provides a beautiful and intuitive way to test Encompass API endpoints with real-time responses and interactive features.

![Moder Interface](https://img.shields.io/badge/Moder-API%20Testing%20Interface-purple?style=for-the-badge&logo=fastapi)

## Features

### Visual Design
- **Futuristic neon theme** with blacks, grays, whites, and neon colors
- **Animated "Moder" title** with purple-pink gradient and neon glow effects
- **Orbitron font** for a console/monospace aesthetic
- **Hover animations** with sliding light effects
- **Responsive design** that works on desktop and mobile

### Functionality
- **Real-time API testing** with live responses
- **Multiple endpoint support** for different Encompass operations
- **Interactive test data** with sample objects
- **Status code display** with color-coded badges
- **Keyboard shortcuts** for quick testing (Ctrl+Enter)
- **Error handling** with clear error messages
- **Loading states** with animated indicators

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd mock-encompass-python-backend
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the server**
   ```bash
   python server.py
   ```

4. **Access the interface**
   Open your browser and navigate to: `http://localhost:8000`

## Available Endpoints

### 1. Get Loan Information
- **Endpoint:** `GET /getLoan/{loanId}`
- **Description:** Retrieves loan information by loan ID
- **Example:** `/getLoan/123`

### 2. Get Conditions
- **Endpoint:** `GET /getConditions/{loanId}`
- **Description:** Retrieves underwriting conditions for a loan
- **Example:** `/getConditions/1234`

### 3. Get List of Documents
- **Endpoint:** `GET /getListOfDocuments/{loanId}`
- **Description:** Retrieves a list of documents associated with a loan
- **Example:** `/getListOfDocuments/123`

### 4. Create Conditions (POST)
- **Endpoint:** `POST /createCondition/{loanId}`
- **Description:** Creates new underwriting conditions for a loan
- **Features:**
  - Accepts comprehensive condition data
  - Includes test data object with all required fields
  - "Add Test" button to preview sample data
  - Real-time request/response display

## Configuration

### Environment Variables

The application uses environment variables for configuration:

```bash
# API Server Configuration
API_SERVER=https://your-api-server.com
```

**Default Configuration:**
- If no `API_SERVER` is set, the application defaults to a Postman mock server
- The mock server provides sample responses for testing

## Usage Guide

### Testing Endpoints

1. **Navigate to the interface** at `http://localhost:8000`
2. **Select an endpoint** from the available cards
3. **Enter a loan ID** in the input field
4. **Click the test button** or use **Ctrl+Enter** for quick testing
5. **View the response** in the formatted output section

### Special Features

#### POST Create Conditions
- **"Test Post Documents"** - Sends the complete test data object
- **"Add Test"** - Shows the sample data structure for reference
- **Real-time display** of both request body and response

#### Keyboard Shortcuts
- **Ctrl+Enter** - Test the currently focused endpoint
- Works with any input field that has focus

## Sample Test Data

The POST endpoint includes a comprehensive test data object with:

```json
{
  "priorTo": "Approval",
  "category": "Credit",
  "owner": "Loan Officer",
  "printExternally": true,
  "printInternally": true,
  "isFulfilled": true,
  "fulfilledDate": "2018-03-30T06:18:25Z",
  "fulfilledBy": {
    "entityId": "bryanborrower",
    "entityType": "User"
  },
  "conditionType": "Underwriting",
  "isRemoved": false,
  "title": "Create UWC Test",
  "description": "Under writing Condition Description",
  "forAllApplications": true,
  "source": "Manual",
  "expectedDate": "2018-04-02T07:00:00Z",
  "status": "Received",
  "statusDate": "2018-03-30T06:18:53Z",
  "daysToReceive": 4,
  "requestedFrom": "devadmin",
  "createdDate": "2018-03-30T06:17:36Z",
  "createdBy": {
    "entityId": "devadmin",
    "entityType": "User"
  },
  "isRequested": true,
  "requestedDate": "2018-03-30T06:18:32Z",
  "requestedBy": {
    "entityId": "bryanborrower",
    "entityType": "User"
  },
  "isReceived": true,
  "receivedDate": "2018-03-30T06:18:53Z",
  "receivedBy": {
    "entityId": "bryanborrower",
    "entityType": "User"
  },
  "comments": [
    {
      "comments": "New Test UWC Comments",
      "forRoleId": 1,
      "forRole": {
        "entityId": "1",
        "entityType": "Role"
      }
    }
  ],
  "documents": [
    {
      "entityId": "{{doc_id}}"
    }
  ]
}
```

## Project Structure

```
mock-encompass-python-backend/
├── server.py              # Main FastAPI application
├── requirements.txt        # Python dependencies
└── README.md             # This file
```

## Dependencies

- **FastAPI** - Modern web framework for building APIs
- **Uvicorn** - ASGI server for running FastAPI applications
- **httpx** - HTTP client for making requests to upstream APIs
- **Pydantic** - Data validation using Python type annotations

## Development

### Running in Development Mode

The server runs with auto-reload enabled by default:

```bash
python server.py
```

This will:
- Start the server on `http://localhost:8000`
- Enable auto-reload for development
- Display real-time logs in the console

### API Documentation

FastAPI automatically generates interactive API documentation:

- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

## Customization

### Styling
The interface uses CSS custom properties and can be easily customized:

- **Color scheme:** Modify CSS variables in the HTML
- **Animations:** Adjust keyframes and transition properties
- **Layout:** Modify grid and flexbox properties

### Adding New Endpoints

To add new endpoints:

1. **Add the endpoint function** in `server.py`
2. **Update the HTML interface** with new cards
3. **Add JavaScript functions** for testing
4. **Update keyboard shortcuts** if needed

## Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Change port in server.py
   uvicorn.run("server:app", host="0.0.0.0", port=8001, reload=True)
   ```

2. **Dependencies not installed**
   ```bash
   pip install -r requirements.txt
   ```

3. **API server not responding**
   - Check the `API_SERVER` environment variable
   - Verify network connectivity
   - Check server logs for detailed error messages

### Error Codes

- **404** - Endpoint not found
- **405** - Method not allowed
- **500** - Internal server error
- **502** - Bad gateway (upstream server error)

## License

All copyrights reserved to Moder and Archwell.

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Support

For support and questions:
- Check the troubleshooting section
- Review the API documentation
- Contact the development team

---

**Built with FastAPI by Moder Team**

*Experience the future of API testing with our futuristic interface.*
