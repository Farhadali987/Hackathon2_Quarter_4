# Infrastructure Specification: Testing Plan

**Feature Branch**: `001-k8s-deployment`
**Created**: 2026-01-01
**Status**: Draft
**Input**: User description: "Execute /sp.specify to create infrastructure specifications for Phase IV. Reference: - @constitution.md (Phase IV) - Previous phases' specs (especially @specs/architecture.md from Phase III) Output the full content of these blueprint/spec files: 1. specs/infrastructure/overview.md – Phase IV goals, local deployment scope 2. specs/infrastructure/docker.md – Containerization requirements for frontend and backend - Base images, ports, env vars, multi-stage builds 3. specs/infrastructure/helm.md – Helm chart structure and values - Releases: todo-frontend, todo-backend, postgres (or neon proxy if needed) - Replicas, resources, env secrets 4. specs/infrastructure/kubernetes.md – Desired cluster state - Deployments, Services (ClusterIP/NodePort), Ingress (minikube), ConfigMaps/Secrets 5. specs/infrastructure/ai-agents.md – Expected usage of Gordon, kubectl-ai, kagent - Example commands and outcomes 6. specs/infrastructure/testing.md – Local testing plan (port-forward, curl, chatbot interaction) Use markdown tables for ports, env vars, resource limits. Make specs unambiguous and AI-agent friendly."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Test Application Deployment (Priority: P1)

As a DevOps engineer, I want to test the application deployment to ensure it works correctly in the Kubernetes environment.

**Why this priority**: Verifying the deployment is essential before considering the task complete.

**Independent Test**: The application can be deployed to Minikube and all components are accessible and functional.

**Acceptance Scenarios**:

1. **Given** Minikube is running, **When** I deploy the application using Helm, **Then** all resources are created successfully.
2. **Given** the application is deployed, **When** I check the pod status, **Then** all pods are in a Running state.
3. **Given** the application is deployed, **When** I access the frontend via ingress, **Then** the web interface loads correctly.

---

### User Story 2 - Test Backend API Functionality (Priority: P2)

As a DevOps engineer, I want to test the backend API functionality to ensure it's processing requests correctly.

**Why this priority**: The backend is the core of the Todo Chatbot application and must function properly.

**Independent Test**: Backend API endpoints can be accessed and respond correctly to requests.

**Acceptance Scenarios**:

1. **Given** the application is deployed, **When** I make a GET request to the backend health endpoint, **Then** I receive a 200 OK response.
2. **Given** the application is deployed, **When** I make API requests to create, read, update, and delete todos, **Then** the requests are processed correctly.
3. **Given** the application is deployed, **When** I send a chatbot request to the backend, **Then** I receive a proper response from the AI service.

---

### User Story 3 - Test Chatbot Interaction (Priority: P3)

As a DevOps engineer, I want to test the chatbot interaction to ensure the full functionality of the Todo Chatbot is working.

**Why this priority**: The chatbot functionality is the key feature of this application and must work end-to-end.

**Independent Test**: Users can interact with the chatbot through the frontend and receive appropriate responses.

**Acceptance Scenarios**:

1. **Given** the application is deployed, **When** I access the frontend and interact with the chatbot, **Then** I receive appropriate responses.
2. **Given** the application is deployed, **When** I ask the chatbot to create a todo, **Then** the todo is created and appears in the todo list.
3. **Given** the application is deployed, **When** I ask the chatbot to list todos, **Then** the chatbot responds with the current list of todos.

### Edge Cases

- What happens when the OpenAI API is unavailable?
- How does the system handle network timeouts during testing?
- What if the database is temporarily unavailable during tests?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a way to access the application locally for testing purposes
- **FR-002**: System MUST allow testing of backend API endpoints using curl or similar tools
- **FR-003**: Users MUST be able to test chatbot functionality through the frontend interface
- **FR-004**: System MUST support port-forwarding for direct access to services
- **FR-005**: System MUST provide clear error messages during testing
- **FR-006**: System MUST log test results for debugging purposes

### Key Entities *(include if feature involves data)*

- **Test Case**: Specific scenario to validate functionality
- **Test Result**: Outcome of executing a test case
- **Port Forward**: Local access to Kubernetes services
- **Curl Command**: HTTP request tool for API testing
- **Chatbot Interaction**: User input and system response

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: All components of the application are accessible after deployment
- **SC-002**: Backend API endpoints return expected responses
- **SC-003**: Chatbot functionality works end-to-end through the frontend
- **SC-004**: All test cases pass on the first attempt
- **SC-005**: Test execution completes within 10 minutes

## Testing Procedures

### Local Access Methods

| Method | Service | Local Port | Kubernetes Port | Purpose |
|--------|---------|------------|-----------------|---------|
| Port Forward | Backend | 8000 | 8000 | Direct API access for testing |
| Port Forward | Frontend | 3000 | 3000 | Direct UI access for testing |
| Ingress | Frontend | 80 (via Minikube IP) | 3000 | Normal user access testing |
| Ingress | Backend | 80/api (via Minikube IP) | 8000 | API access through ingress |

### API Testing Commands

| Test | Curl Command | Expected Response |
|------|--------------|-------------------|
| Health Check | `curl http://localhost:8000/health` | `{"status": "healthy"}` |
| Get Todos | `curl http://localhost:8000/api/todos` | JSON array of todos |
| Create Todo | `curl -X POST http://localhost:8000/api/todos -H "Content-Type: application/json" -d '{"title":"Test Todo","completed":false}'` | JSON of created todo |
| Chatbot Query | `curl -X POST http://localhost:8000/api/chat -H "Content-Type: application/json" -d '{"message":"What can you do?"}'` | JSON response from chatbot |

### Chatbot Interaction Testing

| Interaction | Expected Outcome |
|-------------|------------------|
| "Add a todo: Buy groceries" | Chatbot confirms todo was added and it appears in the list |
| "Show my todos" | Chatbot lists all current todos |
| "Mark the first todo as complete" | Chatbot confirms completion and updates the list |
| "Delete the first todo" | Chatbot confirms deletion and updates the list |
| "What can you do?" | Chatbot provides a helpful response about its capabilities |

### Testing Checklist

- [ ] Minikube is running and accessible
- [ ] Docker images are built and available
- [ ] Helm chart installs without errors
- [ ] All pods are in Running state
- [ ] Services are accessible via port-forward
- [ ] Ingress is accessible via Minikube IP
- [ ] Backend API endpoints return expected responses
- [ ] Frontend loads correctly and connects to backend
- [ ] Chatbot functionality works end-to-end
- [ ] All test cases pass successfully