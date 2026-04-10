# CRM Lists, CRM Owners, Imports, Exports, Limits Tracking

## Lists (Group: CRM)

**Base Path:** `/crm/lists/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/lists/overview

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /crm/lists/2026-03 | Create a list | none |
| POST | /crm/lists/2026-03/batch/read | Fetch multiple lists by IDs | none |
| GET | /crm/lists/2026-03/object-type-id/{objectTypeId}/name/{listName} | Fetch list by name | listName, objectTypeId |
| POST | /crm/lists/2026-03/search | Search lists | none |
| GET | /crm/lists/2026-03/{listId} | Fetch a list | listId |
| PUT | /crm/lists/2026-03/{listId} | Update a list | listId |
| DELETE | /crm/lists/2026-03/{listId} | Delete a list | listId |
| GET | /crm/lists/2026-03/{listId}/memberships | Fetch list memberships | listId |
| PUT | /crm/lists/2026-03/{listId}/memberships/add | Add memberships | listId |
| PUT | /crm/lists/2026-03/{listId}/memberships/add-and-remove | Add and remove memberships | listId |
| PUT | /crm/lists/2026-03/{listId}/memberships/add-from-source-list | Add from another list | listId |
| DELETE | /crm/lists/2026-03/{listId}/memberships/remove-all | Remove all memberships | listId |
| PUT | /crm/lists/2026-03/{listId}/memberships/remove | Remove memberships | listId |
| POST | /crm/lists/2026-03/{listId}/restore | Restore a deleted list | listId |
| PUT | /crm/lists/2026-03/{listId}/update-list-filters | Update list filter definition | listId |
| PUT | /crm/lists/2026-03/{listId}/update-list-name | Update list name | listId |

### Key Schemas
- **ListCreateRequest**: {filterBranch, listFolderId, name, objectTypeId, processingType}
- **PublicObjectList**: {createdAt, id, listType, memberships, name, objectTypeId, processingType, updatedAt}
- **PublicListSearchRequest**: {additionalProperties, count, offset, processingTypes, query, sortBy, sortDirection}
- **MembershipsUpdateInput**: {recordIdsToAdd, recordIdsToRemove}

### Notes
- `processingType`: DYNAMIC (auto-updated), MANUAL, SNAPSHOT
- Lists can be created from filter branches (for dynamic lists) or managed manually
- Membership operations support bulk add/remove
- List membership limited by account subscription

---

## CRM Owners (Group: CRM)

**Base Path:** `/crm/v3/owners`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/owners

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/v3/owners | Get all owners | none |
| GET | /crm/v3/owners/{ownerId} | Get an owner | ownerId |

### Key Schemas
- **PublicOwner**: {archived, createdAt, email, firstName, id, lastName, teams, type, updatedAt, userId}
- **PublicOwnerTeams**: {id, name, primary}

### Notes
- READ-ONLY API — cannot create, update, or delete owners via this API
- Owners correspond to HubSpot users
- Filter by: email, after, limit, archived
- `idProperty` query param: OWNER_ID (default) or USER_ID
- `type` can be PERSON or QUEUE

---

## Imports (Group: CRM)

**Base Path:** `/crm/imports/v3/imports` (STABLE v3)
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/imports

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/imports/v3/imports | Get all imports | none |
| POST | /crm/imports/v3/imports | Start an import | none |
| GET | /crm/imports/v3/imports/{importId} | Get an import | importId |
| POST | /crm/imports/v3/imports/{importId}/cancel | Cancel an import | importId |
| GET | /crm/imports/v3/imports/{importId}/errors | Get import errors | importId |

### Key Schemas
- **PublicImportRequest**: {files, importOperations, importRequestJson}
- **PublicImportResponse**: {createdAt, id, importRequestJson, importSource, metadata, optOutImport, state, updatedAt}
- **PublicImportMetadata**: {counters, fileIds, objectLists, objects}
- **ImportRowCore**: {fileUri, lineNumber, rowData}

### Notes
- POST import requires multipart/form-data with files and JSON config
- Import states: STARTED, PROCESSING, DONE, FAILED, CANCELED, DEFERRED
- Errors endpoint returns line-level import errors
- Must specify column mappings in importRequestJson

---

## Exports (Group: CRM)

**Base Path:** `/crm/exports/2026-03/export`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/exports

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /crm/exports/2026-03/export/async | Start an async export | none |
| GET | /crm/exports/2026-03/export/async/tasks/{taskId}/status | Get export status | taskId |

### Key Schemas
- **PublicExportRequest**: {associatedObjectType, exportName, exportType, format, language, objectProperties, objectType, publicCrmSearchRequest}
- **ActionResponse**: {completedAt, links, requestedAt, startedAt, status}
- **TaskLocator**: {id, links}

### Notes
- Async export — poll status endpoint until complete
- format: XLSX, CSV, XLS
- exportType: LIST, VIEW, OBJECT
- Once done, download link available in links field of status response

---

## Limits Tracking (Group: CRM)

**Base Path:** `/crm/limits-tracking/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/limits-tracking

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/limits-tracking/2026-03/categories | List limit categories | none |
| GET | /crm/limits-tracking/2026-03/{limitCategory}/{objectType} | Get limit info | limitCategory, objectType |

### Key Schemas
- **PublicApiLimitsResponse**: {currentUsage, limitCategory, limitRemaining, limitType, maxUsage, objectType, resetsAt}
- **PublicApiLimitsCategoryResponse**: {categories}

### Notes
- Read-only — check API usage limits for CRM objects
- `limitCategory` examples: TOTAL_RECORDS, PROPERTIES_PER_RECORD
- Returns current usage, maximum, and reset time
