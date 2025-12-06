I want to build a platform for online coding interviews.

The app should be able to do the following:

- Create a link and share it with candidates
- Allow everyone who connects to edit code in the code panel
- Show real-time updates to all connected users
- Support syntax highlighting for multiple languages
- Execute code safely in the browser

Implement this in in 3 steps:

- Step 1: Build the Frontend using React + Vite
- (Later) Step 2: Extract OpenAPI specs from the frontend
- (Later) Step 3: Implement Backend using Express.js

Let's start with Step 1

Notes: 
- Add integration tests covering all of the tool's functionalities.
- Add a README.md file with all the commands for running and testing the application.

Later: 
- I we will contine with steps 2 & 3. 
- I will want to add integration tests for backend separately before running deployment.
- I will want to make it possible to run both client and server at the same time using `concurrently`.
- I will add syntax highlighting for JavaScript and Python at a later phase.
- I will want to execute the code only in the browser using WebAssembly
- I will want to create a Dockerfile for the application and put both the front end and backend in the same container.
- I will want to deploy it to the cloud.
- I will want to create a CI/CD pipeline with github actions with two parts
    - First we run tests (frontend + backend)
    - If tests pass, I want to deploy the update to render

