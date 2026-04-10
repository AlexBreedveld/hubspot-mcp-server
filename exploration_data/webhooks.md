# Webhooks, Datasource Ingestion, OAuth

## Webhooks (Group: Webhooks)

**Base Path:** `/webhooks/2026-03` and `/webhooks-journal/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/webhooks/overview

### Settings Endpoints (3 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /webhooks/2026-03/{appId}/settings | Get settings | appId |
| PUT | /webhooks/2026-03/{appId}/settings | Update settings | appId |
| DELETE | /webhooks/2026-03/{appId}/settings | Delete settings | appId |

### Subscription Endpoints (6 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /webhooks/2026-03/{appId}/subscriptions | List subscriptions | appId |
| POST | /webhooks/2026-03/{appId}/subscriptions | Create subscription | appId |
| POST | /webhooks/2026-03/{appId}/subscriptions/batch/update | Batch update subscriptions | appId |
| GET | /webhooks/2026-03/{appId}/subscriptions/{subscriptionId} | Get subscription | appId, subscriptionId |
| DELETE | /webhooks/2026-03/{appId}/subscriptions/{subscriptionId} | Delete subscription | appId, subscriptionId |
| PATCH | /webhooks/2026-03/{appId}/subscriptions/{subscriptionId} | Update subscription | appId, subscriptionId |

### Subscription Filters Endpoints (5 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /webhooks/2026-03/subscriptions/filters | Create filters | none |
| GET | .../filters/subscription/{subscriptionId} | Get filters for subscription | subscriptionId |
| GET | .../filters/{filterId} | Get filter | filterId |
| DELETE | .../filters/{filterId} | Delete filter | filterId |
| DELETE | .../subscriptions/portals/{portalId} | Delete portal subscriptions | portalId |

### Journal Endpoints (local + global, ~17 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /webhooks-journal/journal-local/2026-03/batch/earliest/{count} | Earliest local batch | count |
| GET | /webhooks-journal/journal-local/2026-03/batch/latest/{count} | Latest local batch | count |
| POST | /webhooks-journal/journal-local/2026-03/batch/read | Batch read local | none |
| GET | /webhooks-journal/journal-local/2026-03/batch/{offset}/next/{count} | Next local from offset | count, offset |
| GET | /webhooks-journal/journal-local/2026-03/earliest | Earliest local entry | none |
| GET | /webhooks-journal/journal-local/2026-03/latest | Latest local entry | none |
| GET | /webhooks-journal/journal-local/2026-03/offset/{offset}/next | Next local entry | offset |
| GET | /webhooks-journal/journal-local/2026-03/status/{statusId} | Local entry status | statusId |
| GET | /webhooks-journal/journal/2026-03/... | (Same pattern for global) | |
| POST | /webhooks-journal/snapshots/2026-03/crm | Create CRM snapshot | none |

### Key Schemas
- **SubscriptionResponse**: {appId, eventType, eventName, active, createdAt, updatedAt, id}
- **Filter** / **FilterCreateRequest**: {conditions: [Condition]}
- **Condition**: {filterType, operator, property, value, values}
- **CrmObjectSnapshotBatchRequest**: CRM object snapshotting input
- **BatchInputSubscriptionBatchUpdateRequest**: Batch subscription updates

### Notes
- `appId` required for most webhook operations
- Settings configure webhook URL + throttling per app
- Subscriptions define which events to listen to
- Filters: advanced filtering on CRM object properties
- Journal: two separate endpoints — `/webhooks-journal/journal-local/` (app-scoped) and `/webhooks-journal/journal/` (global)

---

## Datasource Ingestion (Group: Data Studio) — BETA

**Base Path:** `/data-studio/data-source/2026-09-beta`

### Endpoints (4 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /data-studio/data-source/2026-09-beta | Create data source | none |
| GET | /data-studio/data-source/2026-09-beta/{datasourceId} | Get data source | datasourceId |
| PUT | /data-studio/data-source/2026-09-beta/{datasourceId} | Update data source | datasourceId |
| DELETE | /data-studio/data-source/2026-09-beta/{datasourceId} | Delete data source | datasourceId |

### Key Schemas
- **DataSourceGetResponse**: {columns, createdAt, datasourceId, datasourceName, datasourceType}
- **DataSourceUpdateResponse**: {datasourceId, datasourceName, previewLink}
- **FileColumn**: {name, type}

### Notes
- v2026-09-beta LATEST — early stage, may change
- `previewLink` included in update response

---

## OAuth (Group: Auth)

**Base Path:** `/oauth/2026-03`

### Endpoints (3 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /oauth/2026-03/token | Token endpoint (exchange/refresh) | none |
| POST | /oauth/2026-03/token/introspect | Token introspection | none |
| POST | /oauth/2026-03/token/revoke | Token revocation | none |

### Key Schemas
- **TokenInfoResponseBaseIF**: {active} (from introspect)

### Notes
- Three versions: v1 (legacy stable), v3 (stable), v2026-03 (latest) — use v2026-03
- Token endpoint: exchange authorization codes, refresh tokens
- Introspection: check if token is active
- Revocation: revoke access/refresh tokens
