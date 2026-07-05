# Math Studio

Math Studio is a simple Flask-based calculator web app that helps users perform basic arithmetic, calculate areas of common shapes, and solve quadratic equations.

## Features

- Arithmetic calculator for addition, subtraction, multiplication, and division
- Area calculator for rectangle, square, triangle, and circle
- Quadratic equation solver with real-number solutions
- Clean and responsive web interface

## Project Structure

- `app.py` - Main Flask application
- `calculator/` - Logic for arithmetic, area, and quadratic calculations
- `templates/` - HTML pages for the user interface
- `static/` - CSS files for styling
- `test/` - Unit tests for the calculator functions and routes

## Installation

1. Navigate to the project folder:
   ```bash
   cd my_project
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```
   On Windows:
   ```bash
   venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the App

Start the Flask application with:

```bash
python app.py
```

Then open your browser and visit:

```text
http://127.0.0.1:5000/
```

## Usage

- Open the Arithmetic page to perform basic math operations
- Use the Area page to calculate the area of different shapes
- Open the Quadratic page to solve quadratic equations

## Testing

Run the tests with:

```bash
python -m unittest discover -s test -q
```

## License

This project is open-source and available for educational purposes.
