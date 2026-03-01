# AgencyForge — Delivery SOP

## 1. Onboarding Checklist

After a lead converts to a client and contract is signed:

- [ ] Send welcome email with next steps
- [ ] Share onboarding form (collect access credentials, tool logins, brand assets)
- [ ] Schedule kick-off call
- [ ] Create client record in Agency OS
- [ ] Create project record with selected package
- [ ] Set up shared communication channel (Slack/Telegram)
- [ ] Collect and securely store API keys / credentials (never in plain text)
- [ ] Confirm billing is set up (Stripe link / invoice sent)
- [ ] Send project timeline with milestones

## 2. Implementation Checklist

### Discovery & Design (Week 1)
- [ ] Review onboarding form responses
- [ ] Map current client workflows
- [ ] Identify integration points (APIs, webhooks, tools)
- [ ] Draft system architecture / flow diagram
- [ ] Get client approval on architecture
- [ ] Set up development environment

### Build (Weeks 2-3)
- [ ] Implement core AI agent logic
- [ ] Build integrations (API connections, webhooks)
- [ ] Develop prompts and test with real scenarios
- [ ] Build any UI/dashboard components
- [ ] Set up monitoring and logging
- [ ] Write deployment scripts / Docker configs

### Internal QA (Week 3)
- [ ] Test all happy-path flows end to end
- [ ] Test edge cases and error handling
- [ ] Verify rate limiting and cost controls
- [ ] Check logging — ensure no PII/secrets leak
- [ ] Performance test under expected load
- [ ] Security review (auth, input validation, secrets)

### Client Review (Week 4)
- [ ] Deploy to staging environment
- [ ] Walk client through the system (recorded session)
- [ ] Collect feedback, create punch list
- [ ] Address feedback items
- [ ] Get client sign-off on staging

## 3. QA Checklist

Before any deployment to production:

- [ ] All automated tests pass
- [ ] Manual smoke test of core flows
- [ ] Error handling tested (bad input, API failures, timeouts)
- [ ] Secrets stored in env vars, not in code
- [ ] No hardcoded API keys or credentials
- [ ] Logging works and redacts sensitive data
- [ ] Rate limiting configured
- [ ] Backup/rollback plan documented
- [ ] Monitoring/alerting in place
- [ ] Compliance disclaimers present (if finance/trading related)

## 4. Handoff Checklist

When project is complete and going to production:

- [ ] Deploy to production
- [ ] Verify production environment is working
- [ ] Transfer ownership of infrastructure (if on client's cloud)
- [ ] Deliver documentation package:
  - [ ] System overview / architecture diagram
  - [ ] Runbook (how to restart, troubleshoot, update)
  - [ ] API documentation
  - [ ] Prompt library / configuration guide
- [ ] Conduct training session with client (record it)
- [ ] Share training recording
- [ ] Confirm retainer agreement / support plan
- [ ] Set up recurring check-in cadence
- [ ] Generate final invoice / close out project billing
- [ ] Internal retrospective (what went well, what to improve)

## 5. Ongoing Support Workflow

For clients on a retainer:

1. **Issue reported** → Client sends message via support channel
2. **Triage** → Classify as bug / enhancement / question
3. **Acknowledge** → Respond within SLA (see pricing tiers)
4. **Resolve** → Fix, deploy, and confirm
5. **Log** → Record in activity log with time spent
6. **Monthly report** → Generate status update summarizing:
   - Hours used vs. available
   - Issues resolved
   - System performance metrics
   - Recommendations for next month
