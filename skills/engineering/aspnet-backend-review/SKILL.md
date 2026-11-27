---
name: aspnet-backend-review
description: >-
  Review ASP.NET API and service changes for contract compatibility, C# async
  usage, authentication, authorization, input validation, and data access. Use
  for backend pull requests and design audits.
---

# aspnet-backend-review

## Goal
Review ASP.NET backend changes for correctness, security, performance, and maintainable C# design.

## Inputs
- PR diff / changed files
- Target framework and project layout
- API contracts and data access patterns

## Workflow
1. **Contract and behavior checks**
   - Confirm request/response contract compatibility.
   - Validate status codes and error payload consistency.
2. **C# quality checks**
   - Null handling and guard clauses for inputs.
   - Async/await usage without blocking calls.
   - Clear separation of controller, service, and repository logic.
3. **Security checks**
   - Authentication/authorization enforced on protected endpoints.
   - Input validation and model binding constraints.
   - Sensitive data excluded from logs/responses.
4. **Data and performance checks**
   - Query efficiency and N+1 risk.
   - Correct transaction boundaries and retry behavior.
   - Pagination/filtering for list endpoints.
5. **Validation checks**
   - Ensure tests cover changed behavior.
   - Add focused tests for auth, validation, and failure paths.

## Output Format
- **Risk summary:** critical/high/medium issues.
- **Findings list:** file + impact + exact remediation.
- **Verification checklist:** tests and manual checks to run before merge.

## When to Use / Avoid
- Use for ASP.NET API/service PR reviews and backend design audits.
- Avoid for frontend/mobile-only changes.
