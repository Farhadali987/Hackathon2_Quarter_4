const { spawn } = require('child_process');
const { join } = require('path');

// Get the project root directory
const projectRoot = __dirname;
const frontendDir = join(projectRoot, 'frontend');

console.log('Starting AI Todo Chatbot Application...');

// Function to start the backend
function startBackend() {
    console.log('Starting backend server...');
    
    const backend = spawn('py', ['-3.12', 'run_backend_final.py'], {
        cwd: projectRoot,
        stdio: 'inherit'
    });

    backend.on('close', (code) => {
        console.log(`Backend process exited with code ${code}`);
    });

    return backend;
}

// Function to start the frontend
function startFrontend() {
    console.log('Starting frontend server...');
    
    const frontend = spawn('npx', ['next', 'dev', '-p', '3000'], {
        cwd: frontendDir,
        stdio: 'inherit'
    });

    frontend.on('close', (code) => {
        console.log(`Frontend process exited with code ${code}`);
    });

    return frontend;
}

// Start both servers
const backend = startBackend();
const frontend = startFrontend();

console.log('');
console.log('AI Todo Chatbot Application is running!');
console.log('');
console.log('Backend API: http://127.0.0.1:8000');
console.log('Frontend UI: http://localhost:3000');
console.log('Chat Interface: http://localhost:3000/chat');
console.log('');
console.log('Press Ctrl+C to stop the application');

// Handle termination signals
process.on('SIGINT', () => {
    console.log('\nShutting down servers...');
    backend.kill();
    frontend.kill();
    process.exit();
});

process.on('SIGTERM', () => {
    console.log('\nShutting down servers...');
    backend.kill();
    frontend.kill();
    process.exit();
});