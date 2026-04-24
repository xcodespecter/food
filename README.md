# Smart Health Nutrition Tracker

A modern, responsive web application for individuals to track their daily meals, analyze their nutrition, and receive intelligent recommendations for healthier food alternatives.

## Features

- **Daily Dashboard**: View your macronutrient and caloric progress against customizable daily goals using dynamic progress bars.
- **Meal Timeline**: A structured timeline of 5 standard meals per day (Breakfast, Morning Snack, Lunch, Afternoon Snack, Dinner).
- **Nutritional Details**: Track macros (Carbs, Protein, Fat), calories, and health grades (A-F) for up to 5 items per meal.
- **Smart Suggestion Engine**: Automatically identifies the lowest-scored food item of your day and suggests a healthier, nutritionally superior alternative to help you make better habits.
- **Search & Filters**: Easily look up specific food items or filter your meal history by meal type and health score.

## Tech Stack

- **Backend**: Node.js & Express (provides API endpoints for goals, meals, and alternative suggestions)
- **Frontend**: HTML5, Vanilla JavaScript, CSS3
- **Styling**: Tailwind CSS (via CDN for zero-build setup) & Custom CSS for micro-animations and scrollbars

## Setup Instructions

1. **Prerequisites**: Ensure you have Node.js installed.
2. **Installation**:
   In the project root folder, install the necessary dependencies:
   ```bash
   npm install
   ```
3. **Execution**:
   Start the local development server:
   ```bash
   npm start
   ```
4. **View**:
   Open your browser and navigate to:
   `http://localhost:3000`

## How to Extend

- **Database Integration**: The current application uses dummy data from `data.js`. You can replace the imports in `server.js` with calls to a database like MongoDB or PostgreSQL to persist user data.
- **Authentication**: Add JWT-based user authentication in the Express server to handle personalized daily goals and meal logging per user.
- **Build System**: Currently, Tailwind CSS is used via CDN for rapid prototyping. For production, you can install the Tailwind CLI to compile a minified stylesheet and remove the CDN script from `index.html`.
