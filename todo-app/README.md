# Evolution of Todo: From Console to Cloud-Native AI System

## Project Overview

This project demonstrates the evolution of a simple console-based todo application into a sophisticated, cloud-native, AI-powered system. Following a five-phase approach, we transform a basic Python console app into a full-stack web application with AI chatbot capabilities, containerized deployment with Kubernetes, and advanced cloud-native patterns using Dapr and Redpanda.

## Phase Roadmap

### Phase I: Console Application
- Python 3.13+ console application
- Basic CRUD operations for task management
- In-memory storage with clean architecture
- Command-line interface for task management

### Phase II: Full-Stack Web Application
- Next.js 16+ frontend with App Router
- FastAPI backend with SQLModel
- Neon Serverless PostgreSQL for persistence
- Better Auth for secure authentication
- Responsive UI with task management features

### Phase III: AI-Powered Chatbot
- OpenAI ChatKit frontend
- OpenAI Agents SDK for natural language processing
- MCP (Model Context Protocol) tools for task operations
- Conversational AI interface for task management
- Context-aware responses and smart suggestions

### Phase IV: Containerized Deployment
- Docker containerization for all services
- Helm charts for Kubernetes deployment
- Minikube for local development
- Gordon AI and kubectl-ai for enhanced Kubernetes operations
- Scalable and resilient deployment architecture

### Phase V: Advanced Cloud-Native Features
- Dapr (Distributed Application Runtime) for microservice patterns
- Redpanda for Kafka-compatible event streaming
- DigitalOcean Kubernetes Service (DOKS) deployment
- Event-driven architecture with pub/sub messaging
- Advanced monitoring and observability

## Bonus Features

- Reusable AI agents for each phase of development
- Urdu language support option
- Voice command functionality
- Comprehensive cloud infrastructure blueprints
- Demo videos for each phase

## Repository Structure

```
todo-app/
├── phase1-console/     # Python console application
├── phase2-webapp/      # Next.js + FastAPI full-stack app
├── phase3-ai/          # AI chatbot with MCP tools
├── phase4-k8s/         # Kubernetes deployment with Helm
├── phase5-cloud-native/ # Dapr, Redpanda, advanced features
└── specs/              # Specifications for all phases
```

## Getting Started

For detailed setup instructions for each phase, see the respective README files in each phase directory:

- [Phase I README](todo-app/phase1-console/README.md)
- [Phase II README](todo-app/phase2-webapp/README.md)
- [Phase III README](todo-app/phase3-ai/README.md)
- [Phase IV README](todo-app/phase4-k8s/README.md)
- [Phase V README](todo-app/phase5-cloud-native/README.md)

## Submission Links

- GitHub Repository: [https://github.com/panaversity/hackathon-evolution-of-todo](https://github.com/panaversity/hackathon-evolution-of-todo)
- Demo Video: [Coming Soon]
- Project Presentation: [Coming Soon]

## Technologies Used

- **Languages**: Python 3.13+, TypeScript/JavaScript, YAML
- **Frameworks**: Next.js 16+, FastAPI, SQLModel, React
- **Databases**: Neon Serverless PostgreSQL
- **Authentication**: Better Auth with JWT
- **AI/ML**: OpenAI API, OpenAI Agents SDK, ChatKit
- **Infrastructure**: Docker, Kubernetes, Helm, Minikube, Dapr, Redpanda
- **Cloud**: DigitalOcean Kubernetes Service (DOKS)

## License

MIT License - see the LICENSE file for details.

---

Built with ❤️ for the Panaversity Hackathon II: Evolution of Todo