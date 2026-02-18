# Portfolio Website

A personal portfolio website built with Flask, served with Gunicorn, and designed for deployment on Render.

## Features
-   **Dashboard View**: Displays profile summary, skills, experience, and education.
-   **Data Driven**: Content is loaded from `data.json`.
-   **Chat Interface**: Includes a chat interface powered by OpenAI (requires API key).
-   **Responsive Design**: Mobile-friendly layout.

## Project Structure
-   `app.py`: Main Flask application.
-   `templates/`: HTML templates (`dashboard.html`, `layout.html`).
-   `static/`: Static assets (CSS, JS, images).
-   `data.json`: JSON file containing portfolio data.
-   `requirements.txt`: Python dependencies.

## Setup Instructions

1.  **Clone the repository**:
    ```sh
    git clone <repository-url>
    cd portfolio
    ```

2.  **Create a virtual environment**:
    ```sh
    python -m venv .venv
    source .venv/bin/activate  # On Windows: .venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```sh
    pip install -r requirements.txt
    ```

4.  **Environment Configuration**:
    Create a `.env` file in the root directory:
    ```env
    API_KEY=your_openai_api_key
    ```

5.  **Run Locally**:
    ```sh
    python app.py
    ```
    Visit `http://127.0.0.1:5000`.

## Deployment (Render)

1.  Create a new Web Service on Render.
2.  Connect your repository.
3.  Set the **Build Command** to:
    ```sh
    pip install -r requirements.txt
    ```
4.  Set the **Start Command** to:
    ```sh
    gunicorn app:app
    ```
5.  Add your `API_KEY` in the Render dashboard under **Environment Variables**.
