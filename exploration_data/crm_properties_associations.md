# CRM Properties, Property Validations, Associations, Associations Schema, Pipelines

## Properties (Group: CRM)

**Base Path:** `/crm/properties/2026-03/{objectType}`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/properties

### Endpoints (13 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/properties/2026-03/{objectType} | Read all properties | objectType |
| POST | /crm/properties/2026-03/{objectType} | Create a property | objectType |
| POST | /crm/properties/2026-03/{objectType}/batch/archive | Archive batch | objectType |
| POST | /crm/properties/2026-03/{objectType}/batch/create | Create batch | objectType |
| POST | /crm/properties/2026-03/{objectType}/batch/read | Read batch | objectType |
| GET | /crm/properties/2026-03/{objectType}/groups | Read all property groups | objectType |
| POST | /crm/properties/2026-03/{objectType}/groups | Create a property group | objectType |
| GET | /crm/properties/2026-03/{objectType}/groups/{groupName} | Read a group | groupName, objectType |
| DELETE | /crm/properties/2026-03/{objectType}/groups/{groupName} | Archive a group | groupName, objectType |
| PATCH | /crm/properties/2026-03/{objectType}/groups/{groupName} | Update a group | groupName, objectType |
| GET | /crm/properties/2026-03/{objectType}/{propertyName} | Read a property | objectType, propertyName |
| DELETE | /crm/properties/2026-03/{objectType}/{propertyName} | Archive a property | objectType, propertyName |
| PATCH | /crm/properties/2026-03/{objectType}/{propertyName} | Update a property | objectType, propertyName |

### Key Schemas
- **Property**: {archived, archivedAt, calculated, calculationFormula, createdAt, createdUserId, currencyPropertyName, dataSensitivity, description, displayOrder, fieldType, formField, groupName, hasUniqueValue, hidden, label, name, type}
- **PropertyCreate**: {calculationFormula, currencyPropertyName, dataSensitivity, description, displayOrder, externalOptions, fieldType, formField, groupName, hasUniqueValue, label, name, type}
- **PropertyUpdate**: {calculationFormula, description, displayOrder, fieldType, formField, groupName, hidden, label, type}
- **PropertyGroup**: {archived, displayOrder, label, name}
- **PropertyGroupCreate**: {displayOrder, label, name}
- **OptionInput**: {description, displayOrder, hidden, label, value}
- **BatchInputPropertyCreate**: {inputs}
- **BatchReadInputPropertyName**: {archived, dataSensitivity, inputs}

### Notes
- Property `type` values: bool, enumeration, date, datetime, string, number
- Property `fieldType` values: booleancheckbox, checkbox, radio, select, text, textarea, number, calculation_equation, html, phonenumber, file
- Both `type` and `fieldType` required on create
- `hasUniqueValue: true` creates unique identifier properties (max 10 per object)
- Calculation properties use `fieldType: calculation_equation` with `calculationFormula`
- date property values: ISO 8601 (YYYY-MM-DD) or EPOCH ms at midnight UTC
- datetime: ISO 8601 or UNIX ms
- Checkbox (multiple select): append values with semicolons `;VALUE1;VALUE2`
- Clear a property: set to empty string `""`

---

## Property Validations (Group: CRM)

**Base Path:** `/crm/property-validations/2026-03/{objectTypeId}`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/property-validations

### Endpoints (4 total — mostly read-only)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/property-validations/2026-03/{objectTypeId} | List all validation rules | objectTypeId |
| GET | /crm/property-validations/2026-03/{objectTypeId}/{propertyName} | Get rules for a property | objectTypeId, propertyName |
| GET | /crm/property-validations/2026-03/{objectTypeId}/{propertyName}/rule-type/{ruleType} | Get specific rule | objectTypeId, propertyName, ruleType |
| PUT | /crm/property-validations/2026-03/{objectTypeId}/{propertyName}/rule-type/{ruleType} | Update a rule | objectTypeId, propertyName, ruleType |

### Key Schemas
- **PublicPropertyValidationRule**: {ruleArguments, ruleType, shouldApplyNormalization}
- **PublicPropertyValidationRuleUpdate**: {ruleArguments, shouldApplyNormalization}
- **PublicPropertyValidationRuleMap**: {propertyName, propertyValidationRules}

### Notes
- `objectTypeId` uses internal IDs (e.g., "0-1" for contacts, "0-2" for companies)
- No batch operations

---

## Associations v4 (Group: CRM)

**Base Path:** `/crm/associations/2026-03/{fromObjectType}/{toObjectType}/...`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/associations/associations-v4

### Endpoints (11 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /crm/associations/2026-03/usage/high-usage-report/{userId} | Report high usage | userId |
| POST | /crm/associations/2026-03/{fromObjectType}/{toObjectType}/batch/archive | Remove associations | fromObjectType, toObjectType |
| POST | /crm/associations/2026-03/{fromObjectType}/{toObjectType}/batch/associate/default | Associate records (default) | fromObjectType, toObjectType |
| POST | /crm/associations/2026-03/{fromObjectType}/{toObjectType}/batch/create | Associate records (labelled) | fromObjectType, toObjectType |
| POST | /crm/associations/2026-03/{fromObjectType}/{toObjectType}/batch/labels/archive | Delete specific labels | fromObjectType, toObjectType |
| POST | /crm/associations/2026-03/{fromObjectType}/{toObjectType}/batch/read | Retrieve associations | fromObjectType, toObjectType |
| PUT | /crm/objects/2026-03/{fromObjectType}/{fromObjectId}/associations/default/{toObjectType}/{toObjectId} | Default association | all |
| POST | /crm/objects/2026-03/{objectType}/search | Search objects | objectType |
| GET | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType} | List associations | objectId, objectType, toObjectType |
| PUT | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} | Associate (labelled) | all |
| DELETE | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} | Delete associations | all |

### Key Schemas
- **LabelsBetweenObjectPair**: {fromObjectId, fromObjectTypeId, labels, toObjectId, toObjectTypeId}
- **PublicAssociationMultiWithLabel**: {from, paging, to}
- **MultiAssociatedObjectWithLabel**: {associationTypes, toObjectId}
- **AssociationSpecWithLabel**: {category, label, typeId}
- **PublicAssociationMultiPost**: {from, to, types}
- **BatchInputPublicDefaultAssociationMultiPost**: {inputs}
- **BatchResponseLabelsBetweenObjectPair**: {completedAt, links, requestedAt, results, startedAt, status}

### Notes
- Association types use `category` (HUBSPOT_DEFINED or USER_DEFINED) and `typeId` (numeric)
- Batch read: max 1000 inputs; batch create: max 2000 inputs
- Daily limits: 500K requests for Pro/Enterprise
- Deleting default unlabeled association type removes ALL associations between those records
- High usage report sends file to user's email listing records at 80%+ of limit

---

## Associations Schema (Group: CRM)

**Base Path:** `/crm/associations/2026-03/definitions/...` and `/crm/associations/2026-03/{fromObjectType}/{toObjectType}/labels`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/associations/associations-v4

### Endpoints (9 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/associations/2026-03/definitions/configurations/all | List all association limits | none |
| GET | /crm/associations/2026-03/definitions/configurations/{fromObjectType}/{toObjectType} | Get association limits | fromObjectType, toObjectType |
| POST | .../configurations/{fromObjectType}/{toObjectType}/batch/create | Configure limits | fromObjectType, toObjectType |
| POST | .../configurations/{fromObjectType}/{toObjectType}/batch/purge | Remove limits | fromObjectType, toObjectType |
| POST | .../configurations/{fromObjectType}/{toObjectType}/batch/update | Update limits | fromObjectType, toObjectType |
| GET | /crm/associations/2026-03/{fromObjectType}/{toObjectType}/labels | List labels | fromObjectType, toObjectType |
| PUT | /crm/associations/2026-03/{fromObjectType}/{toObjectType}/labels | Update label | fromObjectType, toObjectType |
| POST | /crm/associations/2026-03/{fromObjectType}/{toObjectType}/labels | Create label | fromObjectType, toObjectType |
| DELETE | /crm/associations/2026-03/{fromObjectType}/{toObjectType}/labels/{associationTypeId} | Delete label | associationTypeId, fromObjectType, toObjectType |

### Key Schemas
- **PublicAssociationDefinitionCreateRequest**: {inverseLabel, label, name}
- **PublicAssociationDefinitionUpdateRequest**: {associationTypeId, inverseLabel, label}
- **AssociationSpecWithLabel**: {category, label, typeId}
- **CollectionResponseAssociationSpecWithLabelNoPaging**: {results}
- **PublicAssociationDefinitionConfigurationCreateRequest**: {category, maxToObjectIds, typeId}
- **PublicAssociationDefinitionUserConfiguration**: {category, label, typeId, userEnforcedMaxToObjectIds}

### Notes
- Manages schema definitions (labels, types, limits) — NOT actual associations between records
- Create association label requires `inverseLabel`, `label`, and `name`
- Configure limits with `maxToObjectIds` to enforce maximum associations per record

---

## Pipelines (Group: CRM)

**Base Path:** `/crm/pipelines/2026-03/{objectType}`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/pipelines

### Endpoints (14 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/pipelines/2026-03/{objectType} | List pipelines | objectType |
| POST | /crm/pipelines/2026-03/{objectType} | Create pipeline | objectType |
| GET | /crm/pipelines/2026-03/{objectType}/{pipelineId} | Get pipeline | objectType, pipelineId |
| PUT | /crm/pipelines/2026-03/{objectType}/{pipelineId} | Replace pipeline | objectType, pipelineId |
| DELETE | /crm/pipelines/2026-03/{objectType}/{pipelineId} | Delete pipeline | objectType, pipelineId |
| PATCH | /crm/pipelines/2026-03/{objectType}/{pipelineId} | Update pipeline | objectType, pipelineId |
| GET | /crm/pipelines/2026-03/{objectType}/{pipelineId}/audit | Pipeline audit | objectType, pipelineId |
| GET | /crm/pipelines/2026-03/{objectType}/{pipelineId}/stages | List stages | objectType, pipelineId |
| POST | /crm/pipelines/2026-03/{objectType}/{pipelineId}/stages | Create stage | objectType, pipelineId |
| GET | .../stages/{stageId} | Get stage | objectType, pipelineId, stageId |
| PUT | .../stages/{stageId} | Replace stage | objectType, pipelineId, stageId |
| DELETE | .../stages/{stageId} | Delete stage | objectType, pipelineId, stageId |
| PATCH | .../stages/{stageId} | Update stage | objectType, pipelineId, stageId |
| GET | .../stages/{stageId}/audit | Stage audit | objectType, pipelineId, stageId |

### Key Schemas
- **Pipeline**: {archived, archivedAt, createdAt, displayOrder, id, label, stages, updatedAt}
- **PipelineInput**: {displayOrder, label, pipelineId, stages}
- **PipelineReplaceInput**: {displayOrder, label, stages}
- **PipelinePatchInput**: {archived, displayOrder, label}
- **PipelineStage**: {archived, archivedAt, createdAt, displayOrder, id, label, metadata, updatedAt, writePermissions}
- **PipelineStageInput**: {displayOrder, label, metadata, stageId}
- **PublicAuditInfo**: {action, fromUserId, identifier, message, portalId, rawObject, timestamp}

### Notes
- Available for: Deals, Tickets, Appointments, Courses, Listings, Orders, Services, Leads, Custom objects
- Deal/ticket/custom object pipelines: up to 100 stages; others: up to 30 stages
- Deal stage `metadata.probability` required (0.0-1.0)
- Ticket stages can have `ticketState` (OPEN/CLOSED)
- DELETE pipeline: use `validateReferencesBeforeDelete=true` param to check for records in pipeline
- PUT replaces entire pipeline/stage; PATCH does partial update
- Audit endpoints track modification history with user IDs and timestamps

---

## CRM Imports (Group: CRM)

**Docs:** https://developers.hubspot.com/docs/guides/api/crm/imports

### Endpoints (located in crm_imports_exports.md)
See crm_imports_exports.md for full details.

---

## CRM Lists (Group: CRM)

**Docs:** https://developers.hubspot.com/docs/guides/api/crm/lists/overview

### Endpoints (located in crm_imports_exports.md)
See crm_imports_exports.md for full details.

---

## CRM Owners (Group: CRM)

**Docs:** https://developers.hubspot.com/docs/guides/api/crm/owners

### Endpoints (located in crm_imports_exports.md)
See crm_imports_exports.md for full details.
