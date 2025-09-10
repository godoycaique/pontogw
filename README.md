# Streamlit Attendance App

This project is a simple Streamlit application designed for logging attendance with a PostgreSQL database backend. It allows users to register their entry and exit times, view attendance records, and calculate total hours worked.

## Features

- User input field for entering a username.
- "Register" button to log the current time.
- Radio button to specify "Entry" or "Exit."
- Display of attendance records in a table format.
- Ability to view total hours worked for the current month and previous months.
- Designed to run on a local network.

## Project Structure

```
streamlit-attendance-app
├── src
│   ├── app.py          # Main entry point of the Streamlit application
│   ├── db.py           # Database connection and data management
│   └── utils.py        # Utility functions for data processing
├── requirements.txt     # Required Python packages
└── README.md            # Project documentation
```

## Setup Instructions

1. **Clone the repository:**
   ```
   git clone <repository-url>
   cd streamlit-attendance-app
   ```

2. **Install the required packages:**
   Make sure you have Python installed, then run:
   ```
   pip install -r requirements.txt
   ```

3. **Set up PostgreSQL:**
   - Ensure you have PostgreSQL installed and running.
   - Create a database for the application.
   - Update the database connection details in `src/db.py`.

4. **Run the application:**
   ```
   streamlit run src/app.py
   ```

5. **Access the application:**
   Open a web browser on your mobile device and navigate to the local IP address of the machine running the application.

## Usage Guidelines

- Enter your username in the input field.
- Select "Entry" or "Exit" using the radio button.
- Click the "Register" button to log the time.
- View the attendance records displayed in the table.

## Contributing

Feel free to submit issues or pull requests for improvements or bug fixes. 

## License

This project is licensed under the MIT License.