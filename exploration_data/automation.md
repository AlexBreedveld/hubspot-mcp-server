# Automation — Sequences, Automation V4, Actions V4

## Sequences (Group: Automation)

**Base Path:** `/automation/sequences/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/automation/sequences

### Endpoints (4 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /automation/sequences/2026-03 | Retrieve sequences | userId |
| POST | /automation/sequences/2026-03/enrollments | Enroll contact in sequence | userId |
| GET | /automation/sequences/2026-03/enrollments/contact/{contactId} | Get enrollment status | contactId |
| GET | /automation/sequences/2026-03/{sequenceId} | Get sequence details | sequenceId, userId |

### Key Schemas
- **PublicSequenceEnrollmentRequest**: {contactId, senderAliasAddress, senderEmail, sequenceId}
- **PublicSequenceEnrollmentResponse**: {enrolledAt, enrolledBy, enrolledByEmail, id, sequenceId}
- **PublicSequenceResponse**: {createdAt, dependencies, folderId, id, name, settings, steps, updatedAt, userId}
- **PublicSequenceLiteResponse**: {createdAt, folderId, id, name, updatedAt, userId}
- **PublicSequenceSettingsResponse**: {eligibleFollowUpDays, id, sellingStrategy, sendWindowEndMinute, sendWindowStartMinute, taskReminderMinute, userId}
- **PublicSequenceStepResponse**: {actionType, createdAt, delayMillis, emailPattern, id, taskPattern, updatedAt}

### Notes
- Scope: `automation.sequences.enrollments.write` or `automation.sequences.read`
- Seat requirement: Sales Hub Pro/Enterprise or Service Hub Pro/Enterprise
- Enrollment limit: 1000 enrollments per portal inbox per day
- `userId` query param required on most endpoints (HubSpot user ID performing the action)

---

## Automation V4 / Workflows (Group: Automation) — DEVELOPER PREVIEW

**Base Path:** `/automation/v4`
**Version:** v4 (DEVELOPER_PREVIEW)

### Endpoints (8 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /automation/v4/flows | List workflows | none |
| POST | /automation/v4/flows | Create workflow | none |
| POST | /automation/v4/flows/batch/read | Batch read workflows | none |
| GET | /automation/v4/flows/email-campaigns | List workflow email campaigns | none |
| GET | /automation/v4/flows/{flowId} | Get workflow | flowId |
| PUT | /automation/v4/flows/{flowId} | Update workflow | flowId |
| DELETE | /automation/v4/flows/{flowId} | Delete workflow | flowId |
| POST | /automation/v4/workflow-id-mappings/batch/read | Batch read workflow ID mappings | none |

### Key Schemas (150+ schemas — highly complex)
- **ApiContactFlow**: Full workflow representation including actions, connections, enrollment criteria
- **ApiConnection**: {edgeType, nextActionId}
- **ApiEnrollmentCriteria**: Various types (association, contact property, dataset-based, etc.)
- **ApiDailyEnrollmentSchedule** / **ApiWeeklyEnrollmentSchedule**: Timing controls
- **ApiABTestBranch**: A/B testing branches
- **ApiCustomCodeAction**: Custom code actions
- **ApiWebhookAuthSettings**: Webhook authentication settings

### Notes
- Both versions (v4 and v2026-09-beta) are DEVELOPER_PREVIEW — not yet stable
- "flows" = HubSpot automation workflows
- Extremely rich schema for workflow configuration, actions, enrollment, and A/B testing

---

## Actions V4 / Custom Workflow Actions (Group: Automation)

**Base Path:** `/automation/actions/2026-03/{appId}`
**Docs:** https://developers.hubspot.com/docs/guides/api/automation/custom-workflow-actions

### Endpoints (18 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /automation/actions/2026-03/{appId} | List action definitions | appId |
| POST | /automation/actions/2026-03/{appId} | Create action definition | appId |
| GET | /automation/actions/2026-03/{appId}/{definitionId} | Get definition | appId, definitionId |
| DELETE | /automation/actions/2026-03/{appId}/{definitionId} | Delete definition | appId, definitionId |
| PATCH | /automation/actions/2026-03/{appId}/{definitionId} | Update definition | appId, definitionId |
| GET | .../functions | List functions for definition | appId, definitionId |
| GET | .../functions/{functionType} | Get functions by type | appId, definitionId, functionType |
| PUT | .../functions/{functionType} | Insert function | appId, definitionId, functionType |
| DELETE | .../functions/{functionType} | Delete function | appId, definitionId, functionType |
| GET | .../functions/{functionType}/{functionId} | Get specific function | appId, definitionId, functionId, functionType |
| PUT | .../functions/{functionType}/{functionId} | Update function | appId, definitionId, functionId, functionType |
| DELETE | .../functions/{functionType}/{functionId} | Archive function | appId, definitionId, functionId, functionType |
| GET | .../requires-object | Get object requirement | appId, definitionId |
| POST | .../requires-object | Set object requirement | appId, definitionId |
| GET | .../revisions | List revisions | appId, definitionId |
| GET | .../revisions/{revisionId} | Get revision | appId, definitionId, revisionId |
| POST | /automation/actions/callbacks/2026-03/complete | Batch complete callbacks | none |
| POST | /automation/actions/callbacks/2026-03/{callbackId}/complete | Complete callback | callbackId |

### Key Schemas
- **CallbackCompletionBatchRequest**: {inputs: [CallbackCompletionRequest]}
- **CallbackCompletionRequest**: {callbackId, failureReasonType, outputFields, requestContext, typedOutputs}
- **FieldTypeDefinition**: {description, externalOptions, externalOptionsReferenceType, fieldType, helpText}
- Various field schemas: ArrayFieldSchema, BooleanFieldSchema, DoubleFieldSchema, IntegerFieldSchema

### Notes
- `appId` path parameter = HubSpot app ID
- Actions created in unpublished state by default; set `published: true` to make visible
- Function types: `PRE_ACTION_EXECUTION` (transforms payload before webhook), `POST_FETCH_OPTIONS` (populates dropdown)
- Callback pattern: use `/callbacks/complete` to signal async action completion
- `inputFieldDependencies`: SINGLE_FIELD and CONDITIONAL_SINGLE_FIELD dependency types
