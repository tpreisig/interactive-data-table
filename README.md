# Client Data Table Application
![Build Status](https://img.shields.io/badge/build-passing-brightgreen)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![Version](https://img.shields.io/badge/version-1.0.0-orange)

## Overview

This is a Reflex web application that displays a client data table with interactive features. The application showcases dynamic row rendering by utilizing Reflex's state management and `foreach` for a data list of clients with their particulars. It supports both light and dark modes for better user experience.

## Application

![Screenshot](assets/dtbl1.png)
![Screenshot](assets/dtbl2.png)



## Features

- **Interactive Data Table**: Displays client data (ID, name, email, age) in a tabular format.
- **Row Selection**: Users can click a "Select" button to highlight and display details of a specific client.
- **Responsive Design**: The table is styled with responsive widths and hover effects for better usability.
- **Dark/Light Mode**: Toggle between dark and light themes using a color mode button.
- **Dynamic Rendering**: Utilizes Reflex's state management and `foreach` for dynamic row rendering.

## Prerequisites

To run this application, ensure you have the following installed:

- Python 3.8 or higher
- Reflex (Pynecone) library
- Pandas library

## Installation

1. **Clone the repository** or create a new project directory.
2. **Install dependencies**:

   ```bash
   pip install reflex pandas
   ```

3. **Initialize Reflex**:
   Run the following command in your project directory to initialize Reflex:

   ```bash
   reflex init
   ```

4. **Run the application**:
   Start the development server with:
   ```bash
   reflex run
   ```
   The application will be available at `http://localhost:3000`.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Contact

Maintained by tpreisig - feel free to reach out!