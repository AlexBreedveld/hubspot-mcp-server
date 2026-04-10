# CRM Objects B - API Exploration Summary

## Projects (Group: CRM)

**Base Path:** https://api.hubapi.com

**Version:** v3

### Endpoints

| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/objects/v3/projects | List | none |
| POST | /crm/objects/v3/projects | Create | (request body) |
| POST | /crm/objects/v3/projects/batch/archive | Archive a batch of projects | (request body) |
| POST | /crm/objects/v3/projects/batch/create | Create a batch of projects | (request body) |
| POST | /crm/objects/v3/projects/batch/read | Read a batch of projects | (request body) |
| POST | /crm/objects/v3/projects/batch/update | Update a batch of projects | (request body) |
| POST | /crm/objects/v3/projects/batch/upsert | Create or update a batch of projects | (request body) |
| POST | /crm/objects/v3/projects/merge | Merge two projects | (request body) |
| POST | /crm/objects/v3/projects/search | Search for projects | (request body) |
| DELETE | /crm/objects/v3/projects/{projectId} | Archive | projectId |
| GET | /crm/objects/v3/projects/{projectId} | Read | projectId |
| PATCH | /crm/objects/v3/projects/{projectId} | Update | projectId, (request body) |

### Key Schemas (37 total)

- **AssociatedId**: {id*:string, type*:string}
- **AssociationSpec**: {associationCategory*:string, associationTypeId*:integer}
- **BatchInputSimplePublicObjectBatchInput**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputForCreate**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputUpsert**: {inputs*:array}
- **BatchInputSimplePublicObjectId**: {inputs*:array}
- **BatchReadInputSimplePublicObjectId**: {idProperty:string, inputs*:array, properties*:array, propertiesWithHistory*:array}
- **BatchResponseSimplePublicObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **CollectionResponseAssociatedId**: {paging:Paging, results*:array}
- **CollectionResponseSimplePublicObjectWithAssociationsForwardPaging**: {paging:ForwardPaging, results*:array}
- **CollectionResponseWithTotalSimplePublicObject**: {paging:Paging, results*:array, total*:integer}
- **Error**: {category*:string, context:object, correlationId*:string, errors:array, links:object, message*:string, subCategory:string}
- **ErrorDetail**: {code:string, context:object, in:string, message*:string, subCategory:string}
- **Filter**: {highValue:string, operator*:string, propertyName*:string, value:string, values:array}
- **FilterGroup**: {filters*:array}
- **ForwardPaging**: {next:NextPage}
- **NextPage**: {after*:string, link:string}
- **Paging**: {next:NextPage, prev:PreviousPage}
- **PreviousPage**: {before*:string, link:string}
- **PublicAssociationsForObject**: {to*:PublicObjectId, types*:array}
- **PublicMergeInput**: {objectIdToMerge*:string, primaryObjectId*:string}
- **PublicObjectId**: {id*:string}
- **PublicObjectSearchRequest**: {after*:string, filterGroups*:array, limit*:integer, properties*:array, query:string, sorts*:array}
- **SimplePublicObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicObjectBatchInput**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputForCreate**: {associations*:array, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputUpsert**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectId**: {id*:string}
- **SimplePublicObjectInput**: {properties*:object}
- **SimplePublicObjectInputForCreate**: {associations*:array, properties*:object}
- **SimplePublicObjectWithAssociations**: {archived*:boolean, archivedAt:string, associations:object, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicUpsertObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, new*:boolean, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **StandardError**: {category*:string, context*:object, errors*:array, id:string, links*:object, message*:string, status*:string, subCategory:object}
- **ValueWithTimestamp**: {sourceId:string, sourceLabel:string, sourceType*:string, timestamp*:string, updatedByUserId:integer, value*:string}

### OAuth Scopes

- `crm.objects.projects.read`
- `crm.objects.projects.write`

## Contracts (Group: CRM)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints

| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/objects/2026-03/contracts | List | none |
| POST | /crm/objects/2026-03/contracts | Create | (request body) |
| POST | /crm/objects/2026-03/contracts/batch/archive | Archive a batch of contracts by ID | (request body) |
| POST | /crm/objects/2026-03/contracts/batch/create | Create a batch of contracts | (request body) |
| POST | /crm/objects/2026-03/contracts/batch/read | Read a batch of contracts by internal ID, or unique property values | (request body) |
| POST | /crm/objects/2026-03/contracts/batch/update | Update a batch of contracts by internal ID, or unique property values | (request body) |
| POST | /crm/objects/2026-03/contracts/batch/upsert | Create or update a batch of contracts by unique property values | (request body) |
| POST | /crm/objects/2026-03/contracts/search | Search for contracts using specified criteria. | (request body) |
| DELETE | /crm/objects/2026-03/contracts/{contractId} | Archive | contractId |
| GET | /crm/objects/2026-03/contracts/{contractId} | Read | contractId |
| PATCH | /crm/objects/2026-03/contracts/{contractId} | Update | contractId, (request body) |
| PUT | /crm/objects/2026-03/{fromObjectType}/{fromObjectId}/associations/default/{toObjectType}/{toObjectId} |  | fromObjectId, fromObjectType, toObjectId, toObjectType |
| DELETE | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} |  | objectId, objectType, toObjectId, toObjectType |
| PUT | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} |  | objectId, objectType, toObjectId, toObjectType, (request body) |

### Key Schemas (39 total)

- **AssociatedId**: {id*:string, type*:string}
- **AssociationSpec**: {associationCategory*:string, associationTypeId*:integer}
- **BatchInputSimplePublicObjectBatchInput**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputForCreate**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputUpsert**: {inputs*:array}
- **BatchInputSimplePublicObjectId**: {inputs*:array}
- **BatchReadInputSimplePublicObjectId**: {idProperty:string, inputs*:array, properties*:array, propertiesWithHistory*:array}
- **BatchResponsePublicDefaultAssociation**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **CollectionResponseAssociatedId**: {paging:Paging, results*:array}
- **CollectionResponseSimplePublicObjectWithAssociationsForwardPaging**: {paging:ForwardPaging, results*:array}
- **CollectionResponseWithTotalSimplePublicObject**: {paging:Paging, results*:array, total*:integer}
- **Error**: {category*:string, context:object, correlationId*:string, errors:array, links:object, message*:string, subCategory:string}
- **ErrorDetail**: {code:string, context:object, in:string, message*:string, subCategory:string}
- **Filter**: {highValue:string, operator*:string, propertyName*:string, value:string, values:array}
- **FilterGroup**: {filters*:array}
- **ForwardPaging**: {next:NextPage}
- **LabelsBetweenObjectPair**: {fromObjectId*:string, fromObjectTypeId*:string, labels*:array, toObjectId*:string, toObjectTypeId*:string}
- **NextPage**: {after*:string, link:string}
- **Paging**: {next:NextPage, prev:PreviousPage}
- **PreviousPage**: {before*:string, link:string}
- **PublicAssociationsForObject**: {to*:PublicObjectId, types*:array}
- **PublicDefaultAssociation**: {associationSpec*:AssociationSpec, from*:PublicObjectId, to*:PublicObjectId}
- **PublicObjectId**: {id*:string}
- **PublicObjectSearchRequest**: {after*:string, filterGroups*:array, limit*:integer, properties*:array, query:string, sorts*:array}
- **SimplePublicObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicObjectBatchInput**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputForCreate**: {associations*:array, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputUpsert**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectId**: {id*:string}
- **SimplePublicObjectInput**: {properties*:object}
- **SimplePublicObjectInputForCreate**: {associations*:array, properties*:object}
- **SimplePublicObjectWithAssociations**: {archived*:boolean, archivedAt:string, associations:object, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicUpsertObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, new*:boolean, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **StandardError**: {category*:string, context*:object, errors*:array, id:string, links*:object, message*:string, status*:string, subCategory:object}
- **ValueWithTimestamp**: {sourceId:string, sourceLabel:string, sourceType*:string, timestamp*:string, updatedByUserId:integer, value*:string}

### OAuth Scopes

- `crm-public-object-api-access`
- `oauth`
- `oauth-access`

## Commerce Subscriptions (Group: CRM)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints

| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/objects/2026-03/subscriptions | Retrieve a list of subscription objects. | none |
| POST | /crm/objects/2026-03/subscriptions | Create a new subscription object. | (request body) |
| POST | /crm/objects/2026-03/subscriptions/batch/archive | Archive multiple subscription objects in a single request. | (request body) |
| POST | /crm/objects/2026-03/subscriptions/batch/create | Batch create subscription objects. | (request body) |
| POST | /crm/objects/2026-03/subscriptions/batch/read | Retrieve a batch of subscription objects by IDs. | (request body) |
| POST | /crm/objects/2026-03/subscriptions/batch/update | Update multiple subscriptions in a batch. | (request body) |
| POST | /crm/objects/2026-03/subscriptions/batch/upsert | Perform a batch upsert operation on subscription objects. | (request body) |
| POST | /crm/objects/2026-03/subscriptions/search | Search for CRM commerce subscriptions using specified criteria. | (request body) |
| DELETE | /crm/objects/2026-03/subscriptions/{subscriptionId} | Delete a subscription. | subscriptionId |
| GET | /crm/objects/2026-03/subscriptions/{subscriptionId} | Retrieve a subscription. | subscriptionId |
| PATCH | /crm/objects/2026-03/subscriptions/{subscriptionId} | Update a subscription. | subscriptionId, (request body) |
| PUT | /crm/objects/2026-03/{fromObjectType}/{fromObjectId}/associations/default/{toObjectType}/{toObjectId} |  | fromObjectId, fromObjectType, toObjectId, toObjectType |
| DELETE | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} |  | objectId, objectType, toObjectId, toObjectType |
| PUT | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} |  | objectId, objectType, toObjectId, toObjectType, (request body) |

### Key Schemas (39 total)

- **AssociatedId**: {id*:string, type*:string}
- **AssociationSpec**: {associationCategory*:string, associationTypeId*:integer}
- **BatchInputSimplePublicObjectBatchInput**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputForCreate**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputUpsert**: {inputs*:array}
- **BatchInputSimplePublicObjectId**: {inputs*:array}
- **BatchReadInputSimplePublicObjectId**: {idProperty:string, inputs*:array, properties*:array, propertiesWithHistory*:array}
- **BatchResponsePublicDefaultAssociation**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **CollectionResponseAssociatedId**: {paging:Paging, results*:array}
- **CollectionResponseSimplePublicObjectWithAssociationsForwardPaging**: {paging:ForwardPaging, results*:array}
- **CollectionResponseWithTotalSimplePublicObject**: {paging:Paging, results*:array, total*:integer}
- **Error**: {category*:string, context:object, correlationId*:string, errors:array, links:object, message*:string, subCategory:string}
- **ErrorDetail**: {code:string, context:object, in:string, message*:string, subCategory:string}
- **Filter**: {highValue:string, operator*:string, propertyName*:string, value:string, values:array}
- **FilterGroup**: {filters*:array}
- **ForwardPaging**: {next:NextPage}
- **LabelsBetweenObjectPair**: {fromObjectId*:string, fromObjectTypeId*:string, labels*:array, toObjectId*:string, toObjectTypeId*:string}
- **NextPage**: {after*:string, link:string}
- **Paging**: {next:NextPage, prev:PreviousPage}
- **PreviousPage**: {before*:string, link:string}
- **PublicAssociationsForObject**: {to*:PublicObjectId, types*:array}
- **PublicDefaultAssociation**: {associationSpec*:AssociationSpec, from*:PublicObjectId, to*:PublicObjectId}
- **PublicObjectId**: {id*:string}
- **PublicObjectSearchRequest**: {after*:string, filterGroups*:array, limit*:integer, properties*:array, query:string, sorts*:array}
- **SimplePublicObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicObjectBatchInput**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputForCreate**: {associations*:array, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputUpsert**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectId**: {id*:string}
- **SimplePublicObjectInput**: {properties*:object}
- **SimplePublicObjectInputForCreate**: {associations*:array, properties*:object}
- **SimplePublicObjectWithAssociations**: {archived*:boolean, archivedAt:string, associations:object, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicUpsertObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, new*:boolean, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **StandardError**: {category*:string, context*:object, errors*:array, id:string, links*:object, message*:string, status*:string, subCategory:object}
- **ValueWithTimestamp**: {sourceId:string, sourceLabel:string, sourceType*:string, timestamp*:string, updatedByUserId:integer, value*:string}

### OAuth Scopes

- `crm-public-object-api-access`
- `crm.objects.subscriptions.read`
- `oauth`
- `oauth-access`

## Commerce Payments (Group: CRM)

**Base Path:** https://api.hubapi.com

**Version:** v3

### Endpoints

| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/v3/objects/commerce_payments | List | none |
| POST | /crm/v3/objects/commerce_payments | Create | (request body) |
| POST | /crm/v3/objects/commerce_payments/batch/archive | Archive a batch of commerce payments by ID | (request body) |
| POST | /crm/v3/objects/commerce_payments/batch/create | Create a batch of commerce payments | (request body) |
| POST | /crm/v3/objects/commerce_payments/batch/read | Read a batch of commerce payments by internal ID, or unique property values | (request body) |
| POST | /crm/v3/objects/commerce_payments/batch/update | Update a batch of commerce payments by internal ID, or unique property values | (request body) |
| POST | /crm/v3/objects/commerce_payments/batch/upsert | Create or update a batch of commerce payments by unique property values | (request body) |
| POST | /crm/v3/objects/commerce_payments/search | Search for commerce payments using specified criteria. | (request body) |
| DELETE | /crm/v3/objects/commerce_payments/{commercePaymentId} | Archive | commercePaymentId |
| GET | /crm/v3/objects/commerce_payments/{commercePaymentId} | Read | commercePaymentId |
| PATCH | /crm/v3/objects/commerce_payments/{commercePaymentId} | Update | commercePaymentId, (request body) |

### Key Schemas (36 total)

- **AssociatedId**: {id*:string, type*:string}
- **AssociationSpec**: {associationCategory*:string, associationTypeId*:integer}
- **BatchInputSimplePublicObjectBatchInput**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputForCreate**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputUpsert**: {inputs*:array}
- **BatchInputSimplePublicObjectId**: {inputs*:array}
- **BatchReadInputSimplePublicObjectId**: {idProperty:string, inputs*:array, properties*:array, propertiesWithHistory*:array}
- **BatchResponseSimplePublicObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **CollectionResponseAssociatedId**: {paging:Paging, results*:array}
- **CollectionResponseSimplePublicObjectWithAssociationsForwardPaging**: {paging:ForwardPaging, results*:array}
- **CollectionResponseWithTotalSimplePublicObject**: {paging:Paging, results*:array, total*:integer}
- **Error**: {category*:string, context:object, correlationId*:string, errors:array, links:object, message*:string, subCategory:string}
- **ErrorDetail**: {code:string, context:object, in:string, message*:string, subCategory:string}
- **Filter**: {highValue:string, operator*:string, propertyName*:string, value:string, values:array}
- **FilterGroup**: {filters*:array}
- **ForwardPaging**: {next:NextPage}
- **NextPage**: {after*:string, link:string}
- **Paging**: {next:NextPage, prev:PreviousPage}
- **PreviousPage**: {before*:string, link:string}
- **PublicAssociationsForObject**: {to*:PublicObjectId, types*:array}
- **PublicObjectId**: {id*:string}
- **PublicObjectSearchRequest**: {after*:string, filterGroups*:array, limit*:integer, properties*:array, query:string, sorts*:array}
- **SimplePublicObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicObjectBatchInput**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputForCreate**: {associations*:array, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputUpsert**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectId**: {id*:string}
- **SimplePublicObjectInput**: {properties*:object}
- **SimplePublicObjectInputForCreate**: {associations*:array, properties*:object}
- **SimplePublicObjectWithAssociations**: {archived*:boolean, archivedAt:string, associations:object, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicUpsertObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, new*:boolean, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **StandardError**: {category*:string, context*:object, errors*:array, id:string, links*:object, message*:string, status*:string, subCategory:object}
- **ValueWithTimestamp**: {sourceId:string, sourceLabel:string, sourceType*:string, timestamp*:string, updatedByUserId:integer, value*:string}

### OAuth Scopes

- `crm.objects.commercepayments.read`
- `crm.objects.commercepayments.write`

## Courses (Group: CRM)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints

| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/objects/2026-03/0-410 | List | none |
| POST | /crm/objects/2026-03/0-410 | Create | (request body) |
| POST | /crm/objects/2026-03/0-410/batch/archive | Archive a batch of courses by ID | (request body) |
| POST | /crm/objects/2026-03/0-410/batch/create | Create a batch of courses | (request body) |
| POST | /crm/objects/2026-03/0-410/batch/read | Read a batch of courses by internal ID, or unique property values | (request body) |
| POST | /crm/objects/2026-03/0-410/batch/update | Update a batch of courses by internal ID, or unique property values | (request body) |
| POST | /crm/objects/2026-03/0-410/batch/upsert | Create or update a batch of courses by unique property values | (request body) |
| POST | /crm/objects/2026-03/0-410/search | Search for objects | (request body) |
| DELETE | /crm/objects/2026-03/0-410/{courseId} | Archive | courseId |
| GET | /crm/objects/2026-03/0-410/{courseId} | Read | courseId |
| PATCH | /crm/objects/2026-03/0-410/{courseId} | Update | courseId, (request body) |
| PUT | /crm/objects/2026-03/{fromObjectType}/{fromObjectId}/associations/default/{toObjectType}/{toObjectId} |  | fromObjectId, fromObjectType, toObjectId, toObjectType |
| DELETE | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} |  | objectId, objectType, toObjectId, toObjectType |
| PUT | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} |  | objectId, objectType, toObjectId, toObjectType, (request body) |

### Key Schemas (39 total)

- **AssociatedId**: {id*:string, type*:string}
- **AssociationSpec**: {associationCategory*:string, associationTypeId*:integer}
- **BatchInputSimplePublicObjectBatchInput**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputForCreate**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputUpsert**: {inputs*:array}
- **BatchInputSimplePublicObjectId**: {inputs*:array}
- **BatchReadInputSimplePublicObjectId**: {idProperty:string, inputs*:array, properties*:array, propertiesWithHistory*:array}
- **BatchResponsePublicDefaultAssociation**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **CollectionResponseAssociatedId**: {paging:Paging, results*:array}
- **CollectionResponseSimplePublicObjectWithAssociationsForwardPaging**: {paging:ForwardPaging, results*:array}
- **CollectionResponseWithTotalSimplePublicObject**: {paging:Paging, results*:array, total*:integer}
- **Error**: {category*:string, context:object, correlationId*:string, errors:array, links:object, message*:string, subCategory:string}
- **ErrorDetail**: {code:string, context:object, in:string, message*:string, subCategory:string}
- **Filter**: {highValue:string, operator*:string, propertyName*:string, value:string, values:array}
- **FilterGroup**: {filters*:array}
- **ForwardPaging**: {next:NextPage}
- **LabelsBetweenObjectPair**: {fromObjectId*:string, fromObjectTypeId*:string, labels*:array, toObjectId*:string, toObjectTypeId*:string}
- **NextPage**: {after*:string, link:string}
- **Paging**: {next:NextPage, prev:PreviousPage}
- **PreviousPage**: {before*:string, link:string}
- **PublicAssociationsForObject**: {to*:PublicObjectId, types*:array}
- **PublicDefaultAssociation**: {associationSpec*:AssociationSpec, from*:PublicObjectId, to*:PublicObjectId}
- **PublicObjectId**: {id*:string}
- **PublicObjectSearchRequest**: {after*:string, filterGroups*:array, limit*:integer, properties*:array, query:string, sorts*:array}
- **SimplePublicObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicObjectBatchInput**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputForCreate**: {associations*:array, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputUpsert**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectId**: {id*:string}
- **SimplePublicObjectInput**: {properties*:object}
- **SimplePublicObjectInputForCreate**: {associations*:array, properties*:object}
- **SimplePublicObjectWithAssociations**: {archived*:boolean, archivedAt:string, associations:object, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicUpsertObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, new*:boolean, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **StandardError**: {category*:string, context*:object, errors*:array, id:string, links*:object, message*:string, status*:string, subCategory:object}
- **ValueWithTimestamp**: {sourceId:string, sourceLabel:string, sourceType*:string, timestamp*:string, updatedByUserId:integer, value*:string}

### OAuth Scopes

- `crm-public-object-api-access`
- `crm.objects.courses.read`
- `crm.objects.courses.write`
- `oauth`
- `oauth-access`

## Services (Group: CRM)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints

| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/objects/2026-03/0-162 | List | none |
| POST | /crm/objects/2026-03/0-162 | Create | (request body) |
| POST | /crm/objects/2026-03/0-162/batch/archive | Archive a batch of services by ID | (request body) |
| POST | /crm/objects/2026-03/0-162/batch/create | Create a batch of services | (request body) |
| POST | /crm/objects/2026-03/0-162/batch/read | Read a batch of services by internal ID, or unique property values | (request body) |
| POST | /crm/objects/2026-03/0-162/batch/update | Update a batch of services by internal ID, or unique property values | (request body) |
| POST | /crm/objects/2026-03/0-162/batch/upsert | Create or update a batch of services by unique property values | (request body) |
| POST | /crm/objects/2026-03/0-162/search | Search across objects | (request body) |
| DELETE | /crm/objects/2026-03/0-162/{serviceId} | Archive | serviceId |
| GET | /crm/objects/2026-03/0-162/{serviceId} | Read | serviceId |
| PATCH | /crm/objects/2026-03/0-162/{serviceId} | Update | serviceId, (request body) |
| PUT | /crm/objects/2026-03/{fromObjectType}/{fromObjectId}/associations/default/{toObjectType}/{toObjectId} |  | fromObjectId, fromObjectType, toObjectId, toObjectType |
| DELETE | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} |  | objectId, objectType, toObjectId, toObjectType |
| PUT | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} |  | objectId, objectType, toObjectId, toObjectType, (request body) |

### Key Schemas (39 total)

- **AssociatedId**: {id*:string, type*:string}
- **AssociationSpec**: {associationCategory*:string, associationTypeId*:integer}
- **BatchInputSimplePublicObjectBatchInput**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputForCreate**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputUpsert**: {inputs*:array}
- **BatchInputSimplePublicObjectId**: {inputs*:array}
- **BatchReadInputSimplePublicObjectId**: {idProperty:string, inputs*:array, properties*:array, propertiesWithHistory*:array}
- **BatchResponsePublicDefaultAssociation**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **CollectionResponseAssociatedId**: {paging:Paging, results*:array}
- **CollectionResponseSimplePublicObjectWithAssociationsForwardPaging**: {paging:ForwardPaging, results*:array}
- **CollectionResponseWithTotalSimplePublicObject**: {paging:Paging, results*:array, total*:integer}
- **Error**: {category*:string, context:object, correlationId*:string, errors:array, links:object, message*:string, subCategory:string}
- **ErrorDetail**: {code:string, context:object, in:string, message*:string, subCategory:string}
- **Filter**: {highValue:string, operator*:string, propertyName*:string, value:string, values:array}
- **FilterGroup**: {filters*:array}
- **ForwardPaging**: {next:NextPage}
- **LabelsBetweenObjectPair**: {fromObjectId*:string, fromObjectTypeId*:string, labels*:array, toObjectId*:string, toObjectTypeId*:string}
- **NextPage**: {after*:string, link:string}
- **Paging**: {next:NextPage, prev:PreviousPage}
- **PreviousPage**: {before*:string, link:string}
- **PublicAssociationsForObject**: {to*:PublicObjectId, types*:array}
- **PublicDefaultAssociation**: {associationSpec*:AssociationSpec, from*:PublicObjectId, to*:PublicObjectId}
- **PublicObjectId**: {id*:string}
- **PublicObjectSearchRequest**: {after*:string, filterGroups*:array, limit*:integer, properties*:array, query:string, sorts*:array}
- **SimplePublicObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicObjectBatchInput**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputForCreate**: {associations*:array, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputUpsert**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectId**: {id*:string}
- **SimplePublicObjectInput**: {properties*:object}
- **SimplePublicObjectInputForCreate**: {associations*:array, properties*:object}
- **SimplePublicObjectWithAssociations**: {archived*:boolean, archivedAt:string, associations:object, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicUpsertObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, new*:boolean, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **StandardError**: {category*:string, context*:object, errors*:array, id:string, links*:object, message*:string, status*:string, subCategory:object}
- **ValueWithTimestamp**: {sourceId:string, sourceLabel:string, sourceType*:string, timestamp*:string, updatedByUserId:integer, value*:string}

### OAuth Scopes

- `crm-public-object-api-access`
- `crm.objects.services.read`
- `crm.objects.services.write`
- `oauth`
- `oauth-access`

## Listings (Group: CRM)

**Base Path:** https://api.hubapi.com

**Version:** v3

### Endpoints

| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/v3/objects/0-420 | List | none |
| POST | /crm/v3/objects/0-420 | Create | (request body) |
| POST | /crm/v3/objects/0-420/batch/archive | Archive a batch of listings by ID | (request body) |
| POST | /crm/v3/objects/0-420/batch/create | Create a batch of listings | (request body) |
| POST | /crm/v3/objects/0-420/batch/read | Read a batch of listings by internal ID, or unique property values | (request body) |
| POST | /crm/v3/objects/0-420/batch/update | Update a batch of listings by internal ID, or unique property values | (request body) |
| POST | /crm/v3/objects/0-420/batch/upsert | Create or update a batch of listings by unique property values | (request body) |
| POST | /crm/v3/objects/0-420/search | Search for listings using various criteria and filters. | (request body) |
| DELETE | /crm/v3/objects/0-420/{listingId} | Archive | listingId |
| GET | /crm/v3/objects/0-420/{listingId} | Read | listingId |
| PATCH | /crm/v3/objects/0-420/{listingId} | Update | listingId, (request body) |

### Key Schemas (36 total)

- **AssociatedId**: {id*:string, type*:string}
- **AssociationSpec**: {associationCategory*:string, associationTypeId*:integer}
- **BatchInputSimplePublicObjectBatchInput**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputForCreate**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputUpsert**: {inputs*:array}
- **BatchInputSimplePublicObjectId**: {inputs*:array}
- **BatchReadInputSimplePublicObjectId**: {idProperty:string, inputs*:array, properties*:array, propertiesWithHistory*:array}
- **BatchResponseSimplePublicObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **CollectionResponseAssociatedId**: {paging:Paging, results*:array}
- **CollectionResponseSimplePublicObjectWithAssociationsForwardPaging**: {paging:ForwardPaging, results*:array}
- **CollectionResponseWithTotalSimplePublicObject**: {paging:Paging, results*:array, total*:integer}
- **Error**: {category*:string, context:object, correlationId*:string, errors:array, links:object, message*:string, subCategory:string}
- **ErrorDetail**: {code:string, context:object, in:string, message*:string, subCategory:string}
- **Filter**: {highValue:string, operator*:string, propertyName*:string, value:string, values:array}
- **FilterGroup**: {filters*:array}
- **ForwardPaging**: {next:NextPage}
- **NextPage**: {after*:string, link:string}
- **Paging**: {next:NextPage, prev:PreviousPage}
- **PreviousPage**: {before*:string, link:string}
- **PublicAssociationsForObject**: {to*:PublicObjectId, types*:array}
- **PublicObjectId**: {id*:string}
- **PublicObjectSearchRequest**: {after*:string, filterGroups*:array, limit*:integer, properties*:array, query:string, sorts*:array}
- **SimplePublicObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicObjectBatchInput**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputForCreate**: {associations*:array, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputUpsert**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectId**: {id*:string}
- **SimplePublicObjectInput**: {properties*:object}
- **SimplePublicObjectInputForCreate**: {associations*:array, properties*:object}
- **SimplePublicObjectWithAssociations**: {archived*:boolean, archivedAt:string, associations:object, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicUpsertObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, new*:boolean, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **StandardError**: {category*:string, context*:object, errors*:array, id:string, links*:object, message*:string, status*:string, subCategory:object}
- **ValueWithTimestamp**: {sourceId:string, sourceLabel:string, sourceType*:string, timestamp*:string, updatedByUserId:integer, value*:string}

### OAuth Scopes

- `crm.objects.listings.read`
- `crm.objects.listings.write`

## Carts (Group: CRM)

**Base Path:** https://api.hubapi.com

**Version:** v3

### Endpoints

| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/v3/objects/carts | Retrieve carts | none |
| POST | /crm/v3/objects/carts | Create a cart | (request body) |
| POST | /crm/v3/objects/carts/batch/archive | Archive a batch of carts | (request body) |
| POST | /crm/v3/objects/carts/batch/create | Create a batch of carts | (request body) |
| POST | /crm/v3/objects/carts/batch/read | Retrieve a batch of carts | (request body) |
| POST | /crm/v3/objects/carts/batch/update | Update a batch of carts | (request body) |
| POST | /crm/v3/objects/carts/batch/upsert | Upsert a batch of carts | (request body) |
| POST | /crm/v3/objects/carts/search | Search for carts | (request body) |
| DELETE | /crm/v3/objects/carts/{cartId} | Delete a cart | cartId |
| GET | /crm/v3/objects/carts/{cartId} | Retrieve a cart | cartId |
| PATCH | /crm/v3/objects/carts/{cartId} | Update a cart | cartId, (request body) |

### Key Schemas (36 total)

- **AssociatedId**: {id*:string, type*:string}
- **AssociationSpec**: {associationCategory*:string, associationTypeId*:integer}
- **BatchInputSimplePublicObjectBatchInput**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputForCreate**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputUpsert**: {inputs*:array}
- **BatchInputSimplePublicObjectId**: {inputs*:array}
- **BatchReadInputSimplePublicObjectId**: {idProperty:string, inputs*:array, properties*:array, propertiesWithHistory*:array}
- **BatchResponseSimplePublicObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **CollectionResponseAssociatedId**: {paging:Paging, results*:array}
- **CollectionResponseSimplePublicObjectWithAssociationsForwardPaging**: {paging:ForwardPaging, results*:array}
- **CollectionResponseWithTotalSimplePublicObject**: {paging:Paging, results*:array, total*:integer}
- **Error**: {category*:string, context:object, correlationId*:string, errors:array, links:object, message*:string, subCategory:string}
- **ErrorDetail**: {code:string, context:object, in:string, message*:string, subCategory:string}
- **Filter**: {highValue:string, operator*:string, propertyName*:string, value:string, values:array}
- **FilterGroup**: {filters*:array}
- **ForwardPaging**: {next:NextPage}
- **NextPage**: {after*:string, link:string}
- **Paging**: {next:NextPage, prev:PreviousPage}
- **PreviousPage**: {before*:string, link:string}
- **PublicAssociationsForObject**: {to*:PublicObjectId, types*:array}
- **PublicObjectId**: {id*:string}
- **PublicObjectSearchRequest**: {after*:string, filterGroups*:array, limit*:integer, properties*:array, query:string, sorts*:array}
- **SimplePublicObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicObjectBatchInput**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputForCreate**: {associations*:array, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputUpsert**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectId**: {id*:string}
- **SimplePublicObjectInput**: {properties*:object}
- **SimplePublicObjectInputForCreate**: {associations*:array, properties*:object}
- **SimplePublicObjectWithAssociations**: {archived*:boolean, archivedAt:string, associations:object, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicUpsertObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, new*:boolean, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **StandardError**: {category*:string, context*:object, errors*:array, id:string, links*:object, message*:string, status*:string, subCategory:object}
- **ValueWithTimestamp**: {sourceId:string, sourceLabel:string, sourceType*:string, timestamp*:string, updatedByUserId:integer, value*:string}

### OAuth Scopes

- `crm.objects.carts.read`
- `crm.objects.carts.write`

## Appointments (Group: CRM)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints

| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| PUT | /crm/objects/2026-03/{fromObjectType}/{fromObjectId}/associations/default/{toObjectType}/{toObjectId} |  | fromObjectId, fromObjectType, toObjectId, toObjectType |
| GET | /crm/objects/2026-03/{objectType} | List | objectType |
| POST | /crm/objects/2026-03/{objectType} | Create a appointment with the given properties and return a copy of the object, | objectType, (request body) |
| POST | /crm/objects/2026-03/{objectType}/batch/archive | Archive a batch of appointments by ID | objectType, (request body) |
| POST | /crm/objects/2026-03/{objectType}/batch/create | Create multiple appointments in a single request. | objectType, (request body) |
| POST | /crm/objects/2026-03/{objectType}/batch/read | Read a batch of appointments by internal ID, or unique property values | objectType, (request body) |
| POST | /crm/objects/2026-03/{objectType}/batch/update | Update a batch of appointments by internal ID, or unique property values | objectType, (request body) |
| POST | /crm/objects/2026-03/{objectType}/batch/upsert | Create or update records identified by a unique property value as specified by t | objectType, (request body) |
| POST | /crm/objects/2026-03/{objectType}/gdpr-delete | GDPR-delete an object | objectType, (request body) |
| POST | /crm/objects/2026-03/{objectType}/merge | Merge two object types together | objectType, (request body) |
| POST | /crm/objects/2026-03/{objectType}/search | Search for appointments based on specified criteria. Learn more about [CRM searc | objectType, (request body) |
| DELETE | /crm/objects/2026-03/{objectType}/{objectId} | Archive | objectId, objectType |
| GET | /crm/objects/2026-03/{objectType}/{objectId} | Read | objectId, objectType |
| PATCH | /crm/objects/2026-03/{objectType}/{objectId} | Update | objectId, objectType, (request body) |
| GET | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType} | Retrieve associated object IDs for a given object type. | objectId, objectType, toObjectType |
| DELETE | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} |  | objectId, objectType, toObjectId, toObjectType |
| PUT | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} |  | objectId, objectType, toObjectId, toObjectType, (request body) |

### Key Schemas (44 total)

- **AssociatedId**: {id*:string, type*:string}
- **AssociationSpec**: {associationCategory*:string, associationTypeId*:integer}
- **AssociationSpecWithLabel**: {category*:string, label:string, typeId*:integer}
- **BatchInputSimplePublicObjectBatchInput**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputForCreate**: {inputs*:array}
- **BatchInputSimplePublicObjectBatchInputUpsert**: {inputs*:array}
- **BatchInputSimplePublicObjectId**: {inputs*:array}
- **BatchReadInputSimplePublicObjectId**: {idProperty:string, inputs*:array, properties*:array, propertiesWithHistory*:array}
- **BatchResponsePublicDefaultAssociation**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObject**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseSimplePublicUpsertObjectWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **CollectionResponseAssociatedId**: {paging:Paging, results*:array}
- **CollectionResponseMultiAssociatedObjectWithLabelForwardPaging**: {paging:ForwardPaging, results*:array}
- **CollectionResponseSimplePublicObjectWithAssociationsForwardPaging**: {paging:ForwardPaging, results*:array}
- **CollectionResponseWithTotalSimplePublicObject**: {paging:Paging, results*:array, total*:integer}
- **Error**: {category*:string, context:object, correlationId*:string, errors:array, links:object, message*:string, subCategory:string}
- **ErrorDetail**: {code:string, context:object, in:string, message*:string, subCategory:string}
- **Filter**: {highValue:string, operator*:string, propertyName*:string, value:string, values:array}
- **FilterGroup**: {filters*:array}
- **ForwardPaging**: {next:NextPage}
- **LabelsBetweenObjectPair**: {fromObjectId*:string, fromObjectTypeId*:string, labels*:array, toObjectId*:string, toObjectTypeId*:string}
- **MultiAssociatedObjectWithLabel**: {associationTypes*:array, toObjectId*:string}
- **NextPage**: {after*:string, link:string}
- **Paging**: {next:NextPage, prev:PreviousPage}
- **PreviousPage**: {before*:string, link:string}
- **PublicAssociationsForObject**: {to*:PublicObjectId, types*:array}
- **PublicDefaultAssociation**: {associationSpec*:AssociationSpec, from*:PublicObjectId, to*:PublicObjectId}
- **PublicGdprDeleteInput**: {idProperty:string, objectId*:string}
- **PublicMergeInput**: {objectIdToMerge*:string, primaryObjectId*:string}
- **PublicObjectId**: {id*:string}
- **PublicObjectSearchRequest**: {after*:string, filterGroups*:array, limit*:integer, properties*:array, query:string, sorts*:array}
- **SimplePublicObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicObjectBatchInput**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputForCreate**: {associations*:array, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectBatchInputUpsert**: {id*:string, idProperty:string, objectWriteTraceId:string, properties*:object}
- **SimplePublicObjectId**: {id*:string}
- **SimplePublicObjectInput**: {properties*:object}
- **SimplePublicObjectInputForCreate**: {associations*:array, properties*:object}
- **SimplePublicObjectWithAssociations**: {archived*:boolean, archivedAt:string, associations:object, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **SimplePublicUpsertObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, new*:boolean, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **StandardError**: {category*:string, context*:object, errors*:array, id:string, links*:object, message*:string, status*:string, subCategory:object}
- **ValueWithTimestamp**: {sourceId:string, sourceLabel:string, sourceType*:string, timestamp*:string, updatedByUserId:integer, value*:string}

### OAuth Scopes

- `crm-public-object-api-access`
- `oauth`
- `oauth-access`

## Deal Splits (Group: CRM)

**Base Path:** https://api.hubapi.com

**Version:** v3

### Endpoints

| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /crm/objects/v3/deals/splits/batch/read | Read a batch of deal split objects by their associated deal object internal ID | (request body) |
| POST | /crm/objects/v3/deals/splits/batch/upsert | Create or replace deal splits for deals with the provided IDs. Deal split percen | (request body) |

### Key Schemas (13 total)

- **BatchInputPublicObjectId**: {inputs*:array}
- **BatchResponseDealToDealSplits**: {completedAt*:string, links:object, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **BatchResponseDealToDealSplitsWithErrors**: {completedAt*:string, errors:array, links:object, numErrors:integer, requestedAt:string, results*:array, startedAt*:string, status*:string}
- **DealToDealSplits**: {id*:string, splits*:array}
- **Error**: {category*:string, context:object, correlationId*:string, errors:array, links:object, message*:string, subCategory:string}
- **ErrorDetail**: {code:string, context:object, in:string, message*:string, subCategory:string}
- **PublicDealSplitInput**: {ownerId*:integer, percentage*:number}
- **PublicDealSplitsBatchCreateRequest**: {inputs*:array}
- **PublicDealSplitsCreateRequest**: {id*:integer, splits*:array}
- **PublicObjectId**: {id*:string}
- **SimplePublicObject**: {archived*:boolean, archivedAt:string, createdAt*:string, id*:string, objectWriteTraceId:string, properties*:object, propertiesWithHistory:object, updatedAt*:string, url:string}
- **StandardError**: {category*:string, context*:object, errors*:array, id:string, links*:object, message*:string, status*:string, subCategory:object}
- **ValueWithTimestamp**: {sourceId:string, sourceLabel:string, sourceType*:string, timestamp*:string, updatedByUserId:integer, value*:string}

### OAuth Scopes

- `deal-splits-access`


---

# Documentation Notes

The documentation notes below supplement the endpoint and schema data above with important context gathered from the HubSpot developer documentation.

## Projects - Documentation Notes
- Standard CRM object API with full CRUD + batch + search + merge
- Scope: crm.objects.projects.read/write
- All tiers (FREE and up) supported
- Uses versioned path: /crm/objects/v3/projects
- No native association endpoints in v3 spec (use separate association API)

## Contracts - Documentation Notes
- 2026-03 API version includes association management endpoints (PUT/DELETE)
- Uses versioned path: /crm/objects/2026-03/contracts
- Scope: crm-public-object-api-access, oauth, oauth-access
- Associations use generic endpoint pattern

## Commerce Subscriptions - Documentation Notes
- REQUIRES HubSpot payments or Stripe payment processing setup
- Must create a line item first, then associate with the subscription
- Key properties: hs_status, hs_recurring_billing_start_date, hs_recurring_billing_frequency
- By default subscriptions are non-billable - set hs_invoice_creation for billable
- Subscriptions can only be deleted if expired or cancelled (for billable ones)
- Additional endpoints OUTSIDE this API: pause, unpause, cancel
- Cannot set associations via this API - use HubSpot UI or association v4 endpoints
- Scopes needed: crm.objects.subscriptions.read/write, crm.schemas.subscriptions.read, etc.

## Commerce Payments - Documentation Notes
- REQUIRES HubSpot payments or Stripe payment processing setup
- Cannot modify or delete payments created through Commerce Hub payment processing
- API is for tracking payments received outside Commerce Hub, NOT for payment processing
- Key required properties for creation: hs_initial_amount, hs_initiated_date
- Status values: processing, succeeded, failed, partially_refunded, refunded, etc.
- Many read-only properties (hs_payment_id, hs_digital_wallet_type, etc.)
- Deleted payments go to recycling bin, permanent after 90 days
- Scope: crm.objects.commercepayments.read/write

## Courses - Documentation Notes
- Uses object type ID 0-410 in path
- 2026-03 version includes association endpoints
- Scope: crm.objects.courses.read/write + crm-public-object-api-access

## Services - Documentation Notes
- Uses object type ID 0-162 in path
- 2026-03 version includes association endpoints
- Scope: crm.objects.services.read/write + crm-public-object-api-access

## Listings - Documentation Notes
- Uses object type ID 0-420 in path
- v3 API (no native association endpoints in this spec version)
- Scope: crm.objects.listings.read/write

## Carts - Documentation Notes
- Used for ecommerce purchase data syncing with platforms like Shopify/NetSuite
- Can associate with contacts(586), deals(1347), discounts(588), line items(590), orders(592), quotes(732), tickets(594)
- Key properties: hs_cart_name, hs_external_cart_id, hs_source_store, hs_external_status, etc.
- Scope: crm.objects.carts.read/write

## Appointments - Documentation Notes
- Uses dynamic objectType parameter - API works with any custom object type
- 2026-03 version includes GDPR delete and merge endpoints
- Has AssociationSpecWithLabel and MultiAssociatedObjectWithLabel schemas
- Has PublicGdprDeleteInput and PublicMergeInput schemas
- Scope: crm-public-object-api-access, oauth, oauth-access

## Deal Splits - Documentation Notes
- REQUIRES Sales Hub Enterprise subscription
- Deal split percentages must sum to 1.0 (100%) with up to 8 decimal places
- The deals owner must always be included as a split owner
- Upsert replaces ALL existing splits for a deal - it is NOT additive
- Scope: deal-splits-access
- Only 2 endpoints: batch/read and batch/upsert - no individual CRUD, no search, no merge
- If any deal in a batch request fails validation, the entire request fails
