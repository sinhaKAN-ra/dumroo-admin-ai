# DumrooAdminAI

A Python-based AI system that answers natural language queries about student data with role-based access control. This system allows school administrators to ask questions in plain English about student performance, attendance, and other metrics while ensuring data privacy through granular access controls.

## ✨ Features

- **Natural Language Interface**: Ask questions in plain English
- **Role-Based Access Control**: Granular permissions based on user roles
- **Data Privacy**: Users only see data they're authorized to access
- **Flexible Data Source**: Works with CSV or JSON data
- **Smart Query Processing**: Understands context and follows up with clarifying questions

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/dumroo-admin-ai.git
   cd dumroo-admin-ai
   ```

2. **Set up a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables**
   Create a `.env` file in the project root with your OpenAI API key:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

5. **Make the launcher script executable** (Linux/Mac)
   ```bash
   chmod +x run.sh
   ```

## 🛠️ Usage

### Web Interface (Recommended)

Run the Streamlit web interface using the launcher script:

```bash
# Method 1: Using the shell script (Linux/Mac)
./run.sh

# Method 2: Using Python directly
PYTHONPATH=$PYTHONPATH:. streamlit run src/dumroo_admin_ai/app_ui.py
```

The launcher script handles setting up the Python path correctly. If you're on Windows, you can use the second method or create a batch file.

### Command Line Interface

Alternatively, you can use the command line interface:

Run in interactive mode:
```bash
python -m dumroo_admin_ai.app --username alice
```

Or run a single query:
```bash
python -m dumroo_admin_ai.app --username alice --query "Show me students who haven't submitted their homework"
```

### Available Usernames for Testing

- **Teachers**: alice, bob, frank, grace, heidi, ivan, trent, walter, wendy
- **Admins**: charlie, judy
- **Super Admin**: david
- **Students**: eve, mallory, peggy

### Available User Roles

- **teacher**: Can view data for their assigned grade/class/region
- **admin**: Can view data for their entire region
- **super_admin**: Full access to all data
- **student**: Can only view their own data

### Example Queries

1. **For Teachers**
   - "Which students in my class haven't submitted their homework?"
   - "What's the average quiz score for my class?"
   - "Show me performance trends for my students this month"

2. **For Admins**
   - "Compare performance between Grade 8 classes in my region"
   - "List all students with scores below 70% in my region"
   - "What's the average attendance rate per grade in my region?"

3. **For Super Admins**
   - "Show me all students with missing assignments across all regions"
   - "Generate a report on regional performance differences"
   - "Which classes have the highest average test scores?"

## 🔒 Role-Based Access Control

The system enforces the following access rules:

| Role | Access Level |
|------|-------------|
| Student | Own data only |
| Teacher | Assigned grade/class |
| Admin | All data in assigned region |
| Super Admin | Full access to all data |

## 🛠️ Development

### Project Structure
```
dumroo-admin-ai/
├── src/
│   └── dumroo_admin_ai/
│       ├── __init__.py
│       ├── app.py          # Main application
│       ├── data_handler.py # Data loading and filtering
│       ├── query_processor.py # NLP and query processing
│       └── rbac.py         # Role-based access control
├── data/
│   └── student_data.csv    # Sample dataset
├── tests/                  # Unit tests
├── .env.example           # Example environment variables
└── requirements.txt       # Project dependencies
```

### Running Tests
```bash
pytest tests/
```

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Available Users

| Username | Role        | Access Level                     |
|----------|-------------|----------------------------------|
| david    | super_admin | Full access to all data          |
| charlie  | admin       | Access to data in East region    |
| judy     | admin       | Access to data in West region    |
| alice    | teacher     | Grade 10, Class A, North region  |
| bob      | teacher     | All grades, South region         |
| eve      | student     | Access to own data only (ID: 5)  |

## Example Queries

- "What is the average score for Grade 10 students?"
- "Show me all students who haven't submitted their work"
- "What's the highest score in Class A?"
- "List all students from the North region"
- "What's my score?" (for students)

## Project Structure

```
dumroo-admin-ai/
├── data/                   # Sample data files
│   └── student_data.csv
├── src/
│   └── dumroo_admin_ai/    # Main package
│       ├── __init__.py     # Package initialization
│       ├── app.py          # Main application entry point
│       ├── data_handler.py # Data loading and processing
│       ├── query_processor.py # NLP query processing
│       └── rbac.py         # Role-based access control
├── tests/                  # Unit tests
├── .env.example           # Example environment variables
├── .gitignore
├── README.md
├── requirements.txt
└── setup.py
```

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.
