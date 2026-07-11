pipeline {
    agent any
    
    environment {
        APP_NAME = 'flask-app'
        DOCKER_IMAGE = 'flask-app:latest'
    }
    
    stages {
        stage('Checkout') {
            steps {
                echo '📦 Checking out code from GitHub...'
                checkout scm
            }
        }
        
        stage('Setup Environment') {
            steps {
                echo '🔧 Checking environment...'
                sh '''
                    echo "Current directory:"
                    pwd
                    echo "Files in workspace:"
                    ls -la
                    echo "Docker version:"
                    docker --version || echo "Docker not installed"
                    echo "Python version:"
                    python3 --version || echo "Python3 not installed"
                '''
            }
        }
        
        stage('Build Docker Image') {
            steps {
                echo '🐳 Building Docker image...'
                sh '''
                    docker build -t ${APP_NAME}:latest .
                    docker images | grep ${APP_NAME}
                '''
            }
        }
        
        stage('Deploy Application') {
            steps {
                echo '🚀 Deploying application...'
                sh '''
                    # Stop and remove existing container
                    docker stop ${APP_NAME} 2>/dev/null || true
                    docker rm ${APP_NAME} 2>/dev/null || true
                    
                    # Run new container
                    docker run -d --name ${APP_NAME} -p 5000:5000 --restart unless-stopped ${APP_NAME}:latest
                    
                    # Wait for container to start
                    sleep 5
                    
                    # Test the application
                    echo "Testing application..."
                    curl -s http://localhost:5000/ || echo "Application is starting..."
                    curl -s http://localhost:5000/health || echo "Health check pending"
                    
                    echo "Container status:"
                    docker ps | grep ${APP_NAME}
                '''
            }
        }
    }
    
    post {
        success {
            echo '✅ Deployment successful! 🎉'
            echo '🌐 Application is running at: http://54.237.240.55:5000'
        }
        failure {
            echo '❌ Deployment failed! Please check the logs above.'
        }
        always {
            echo '🏁 Pipeline execution completed.'
        }
    }
}
