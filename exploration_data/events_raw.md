## Events (Group: Events)

**Base Path:** 
**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /events/event-occurrences/2026-03 | Retrieve event occurrences | none |
| GET | /events/event-occurrences/2026-03/event-types | Retrieve event types | none |

### Key Schemas
- ErrorDetail: { code, context, in, message, subCategory }
- CollectionResponseExternalUnifiedEvent: { paging, results }
- ExternalUnifiedEvent: { eventType, id, objectId, objectType, occurredAt, properties }
- PreviousPage: { before, link }
- Paging: { next, prev }
- Error: { category, context, correlationId, errors, links, message }
- VisibleExternalEventTypeNames: { eventTypes }
- NextPage: { after, link }

### Security Schemes
- developer_hapikey: apiKey
- hapikey: apiKey
- oauth2: OAuth2 (authorizationCode)
- private_apps: apiKey
- private_apps_legacy: apiKey

### OAuth Scopes Used
- oauth-access

### Product Tier Requirements
- marketing: ENTERPRISE
- sales: ENTERPRISE
- service: ENTERPRISE
- cms: ENTERPRISE
- commerce: ENTERPRISE
- crmHub: ENTERPRISE
- dataHub: ENTERPRISE

## Send Event Completions (Group: Events)

**Base Path:** 
**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /events/2026-03/send | Send a custom event occurrence | none |
| POST | /events/2026-03/send/batch | Send a batch of event occurrences | none |

### Key Schemas
- ErrorDetail: { code, context, in, message, subCategory }
- BehavioralEventHttpCompletionRequest: { email, eventName, objectId, occurredAt, properties, utk }
- Error: { category, context, correlationId, errors, links, message }
- BatchedBehavioralEventHttpCompletionRequest: { inputs }

### Security Schemes
- developer_hapikey: apiKey
- hapikey: apiKey
- oauth2: OAuth2 (authorizationCode)
- private_apps: apiKey
- private_apps_legacy: apiKey

### OAuth Scopes Used
- behavioral-events-ingestion

### Product Tier Requirements
- marketing: ENTERPRISE
- sales: ENTERPRISE
- service: ENTERPRISE
- cms: ENTERPRISE
- commerce: ENTERPRISE
- crmHub: ENTERPRISE
- dataHub: ENTERPRISE

## Manage Event Definitions (Group: Events)

**Base Path:** 
**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /events/2026-03/event-definitions | Retrieve event definitions | none |
| POST | /events/2026-03/event-definitions | Create custom event definition | none |
| GET | /events/2026-03/event-definitions/{eventName} | Retrieve a custom event definition | eventName |
| PATCH | /events/2026-03/event-definitions/{eventName} | Update a custom event definition | eventName |
| DELETE | /events/2026-03/event-definitions/{eventName} | Delete an event definition | eventName |
| POST | /events/2026-03/event-definitions/{eventName}/property | Create a property for an event definition | eventName |
| PATCH | /events/2026-03/event-definitions/{eventName}/property/{propertyName} | Update an existing custom event property | eventName, propertyName |
| DELETE | /events/2026-03/event-definitions/{eventName}/property/{propertyName} | Delete a property from a custom event definition | eventName, propertyName |
| POST | /events/2026-03/send/batch |  | none |

### Key Schemas
- RollingPropertyUpdatedOperation: { defaultValue, includeObjectsWithNoValueSet, numberOfDays, operationType, operator, operatorName }
- ExternalPrimaryObjectResolutionRule: { eventPropertyName, targetObjectPropertyName }
- TodayReference: { hour, millisecond, minute, referenceType, second }
- NowReference: { hour, millisecond, minute, referenceType, second }
- RangedTimeOperation: { defaultValue, includeObjectsWithNoValueSet, lowerBoundEndpointBehavior, lowerBoundTimePoint, operationType, operator }
- ErrorDetail: { code, context, in, message, subCategory }
- BehavioralEventHttpCompletionRequest: { email, eventName, objectId, occurredAt, properties, utk }
- QuarterReference: { day, hour, millisecond, minute, month, referenceType }
- RelativeComparativeTimestampRefineBy: { comparison, timeOffset, type }
- CalendarDatePropertyOperation: { defaultValue, fiscalYearStart, includeObjectsWithNoValueSet, operationType, operator, operatorName }
- ExternalBehavioralEventTypeDefinitionPatch: { description, label }
- StringPropertyOperation: { defaultValue, includeObjectsWithNoValueSet, operationType, operator, operatorName, propertyType }
- TimeOffset: { amount, offsetDirection, timeUnit }
- ExternalBehavioralEventPropertyCreate: { description, label, name, options, type }
- ExternalBehavioralEventTypeDefinitionEgg: { customMatchingId, description, includeDefaultProperties, label, name, primaryObject }
- FiscalQuarter: { day, hour, millisecond, minute, month, referenceType }
- YearReference: { day, hour, millisecond, minute, month, referenceType }
- ExternalObjectResolutionMappingRequest: { primaryObjectRule }
- DatePoint: { day, hour, millisecond, minute, month, second }
- Paging: { next, prev }
- AbsoluteRangedTimestampRefineBy: { lowerTimestamp, rangeType, type, upperTimestamp }
- AllPropertyTypesOperation: { coalescingRefineBy, defaultValue, includeObjectsWithNoValueSet, operationType, operator, operatorName }
- DateTimePropertyOperation: { defaultValue, includeObjectsWithNoValueSet, operationType, operator, operatorName, propertyType }
- ComparativeDatePropertyOperation: { comparisonPropertyName, defaultComparisonValue, defaultValue, includeObjectsWithNoValueSet, operationType, operator }
- ComparativeStringPropertyOperation: { comparisonPropertyName, defaultValue, includeObjectsWithNoValueSet, operationType, operator, operatorName }
- ... and 42 more schemas

### Security Schemes
- developer_hapikey: apiKey
- hapikey: apiKey
- oauth2: OAuth2 (authorizationCode)
- private_apps: apiKey
- private_apps_legacy: apiKey

### OAuth Scopes Used
- behavioral-events-external-api
- behavioral-events-ingestion

### Product Tier Requirements
- marketing: ENTERPRISE
- sales: ENTERPRISE
- service: ENTERPRISE
- cms: ENTERPRISE
- commerce: ENTERPRISE
- crmHub: ENTERPRISE
- dataHub: ENTERPRISE
