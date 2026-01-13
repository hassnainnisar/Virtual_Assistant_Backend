# Step 1: Use an official Python image from Docker Hub
FROM python:3.9-slim

# Step 2: Set the working directory inside the container
WORKDIR /app

# Step 3: Copy the requirements.txt first (so it can be cached)
COPY requirements.txt /app/

# Step 4: Install the required Python packages from requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Verify that the google-genai package is installed (this will list the installed package details)
RUN pip show google-genai  # This will show details of the google-genai package during the build

# Step 6: Copy all files from your project directory to the container
COPY . /app


# Step 7: Expose the port that your app will run on
EXPOSE 5000

# Step 8: Command to run your Flask app
CMD ["python", "./app.py"]
