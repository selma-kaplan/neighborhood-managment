# Neighborhood Management System

A comprehensive Python application for managing and analyzing Turkish neighborhoods data. This system allows users to search, filter, add, delete, and update neighborhood information organized by province and district.

## Features

- **Search Functionality**
  - Exact match search for neighborhoods
  - Partial match search with substring matching

- **Data Management**
  - List neighborhoods by province
  - List neighborhoods by province and district
  - Add new neighborhoods
  - Delete neighborhoods
  - Update neighborhood information
  - Move neighborhoods between districts

- **Visualization**
  - Generate bar charts by district within a province
  - Generate pie charts by district within a province

- **Statistical Analysis**
  - Find the most common neighborhood names
  - Identify provinces with the fewest and most neighborhoods
  - Calculate average neighborhoods per province
  - Compute standard deviation of neighborhoods

## Project Structure

```
.
├── main.py                      # Main application entry point with menu system
├── neighborhoods_module.py      # Core module with all functions
├── neighborhoods.txt            # Data file containing neighborhood information
└── README.md                    # This file
```

## Data Format

The `neighborhoods.txt` file contains neighborhood data in the following format:
```
NEIGHBORHOOD_NAME PROVINCE -> DISTRICT -> TOWN
```

Example:
```
AKÖREN ADANA -> ALADAĞ -> ALADAĞ-DISTRICT CENTER
MANSURLU ADANA -> ALADAĞ -> ALADAĞ-DISTRICT CENTER
```

## Installation

### Prerequisites
- Python 3.6 or higher
- pip (Python package installer)

### Setup

1. Clone or download this repository
2. Install required dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python main.py
```

The application will display a menu with 13 options:

1. **Exact match search** - Search for a specific neighborhood by exact name
2. **Partial match search** - Search for neighborhoods containing a substring
3. **List by province** - Display all neighborhoods in a province (ascending/descending)
4. **List by province/district** - Display neighborhoods in a specific district (ascending/descending)
5. **Add a neighborhood** - Add a new neighborhood to a province/district
6. **Delete a neighborhood** - Remove a neighborhood from the system
7. **Update a neighborhood** - Modify neighborhood information
8. **Move a neighborhood** - Transfer a neighborhood to a different location
9. **Bar chart** - Visualize neighborhoods by district in a bar chart
10. **Pie chart** - Visualize neighborhoods by district in a pie chart
11. **Most common neighborhood names** - Find the most frequently occurring neighborhood names
12. **Province statistics** - Display provinces with the fewest and most neighborhoods
13. **Average and standard deviation** - Calculate statistical measures per province

## Technical Details

### Locale Support
The application uses Turkish locale (`tr_TR.UTF-8`) for proper string sorting and Turkish character handling, including special characters like "İ" (capital I with dot).

### Input Format
For operations requiring province/district input, use the format:
```
Province/District
```

### Sorting Options
When listing neighborhoods, you can choose:
- **a** for Ascending order
- **d** for Descending order

## Requirements

- Python 3.6+
- matplotlib (for chart visualization)

See `requirements.txt` for complete dependency list.

## Notes

- The application handles Turkish characters correctly
- Input is case-insensitive for most operations
- Character "i" is automatically converted to "İ" in searches and entries
- All neighborhoods are stored in uppercase for consistency

## License

This project is open source and available under the MIT License.

## Author

Created for neighborhood data management and analysis.
