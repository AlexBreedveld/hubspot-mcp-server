# CMS — Content Audit, Pages, URL Mappings, URL Redirects, Authors, Posts, Blog Settings, HubDB, Site Search, Source Code, Tags, Domains, Media Bridge

## Common CMS Patterns
- All use `https://api.hubapi.com` as base URL
- All use version `2026-03` in paths
- Pagination: `after` cursor-based with ForwardPaging/NextPage schemas
- Batch ops: `/batch/archive`, `/batch/create`, `/batch/read`, `/batch/update`
- Multi-language pattern (blog resources + pages): `attach-to-lang-group`, `create-language-variation`, `detach-from-lang-group`, `set-new-lang-primary`, `update-languages`
- Draft/publish workflow (pages, posts): `/{id}/draft`, `/draft/push-live`, `/draft/reset`
- Revisions: `/{id}/revisions/{revisionId}` with `restore` actions
- Error schemas: `Error` {category, correlationId, message, subCategory} + `ErrorDetail`

---

## CMS Content Audit (Group: CMS)

**Base Path:** `/cms/audit-logs/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/cms/content-audit

### Endpoints (2 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /cms/audit-logs/2026-03 | List audit logs | none |
| POST | /cms/audit-logs/2026-03/export | Export audit logs | none |

### Key Schemas
- **PublicAuditLog**: {event, fullName, meta, objectId, objectName, objectType, timestamp, userId}
- **CmsAuditLoggingExportSettings**: {email, filters, format, portalId, recipientUserIds, type, userId}

### Notes
- Optional GET params: after, before, eventType, limit, objectId, objectType, sort, userId
- Export generates a file of audit logs

---

## Pages (Group: CMS)

**Base Path:** `/cms/pages/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/cms/pages

### Endpoints (~72 total — landing-pages AND site-pages share the same structure)

#### Landing Pages (sample of key endpoints)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /cms/pages/2026-03/landing-pages | List landing pages | none |
| POST | /cms/pages/2026-03/landing-pages | Create landing page | none |
| GET | /cms/pages/2026-03/landing-pages/{objectId} | Get page | objectId |
| DELETE | /cms/pages/2026-03/landing-pages/{objectId} | Delete page | objectId |
| PATCH | /cms/pages/2026-03/landing-pages/{objectId} | Update page | objectId |
| GET | /cms/pages/2026-03/landing-pages/{objectId}/draft | Get draft | objectId |
| PATCH | /cms/pages/2026-03/landing-pages/{objectId}/draft | Update draft | objectId |
| POST | /cms/pages/2026-03/landing-pages/{objectId}/draft/push-live | Publish draft | objectId |
| POST | /cms/pages/2026-03/landing-pages/{objectId}/draft/reset | Reset draft | objectId |
| POST | /cms/pages/2026-03/landing-pages/ab-test/create-variation | Create A/B variation | none |
| POST | /cms/pages/2026-03/landing-pages/ab-test/end | End A/B test | none |
| POST | /cms/pages/2026-03/landing-pages/batch/archive | Batch delete | none |
| POST | /cms/pages/2026-03/landing-pages/batch/create | Batch create | none |
| POST | /cms/pages/2026-03/landing-pages/batch/read | Batch read | none |
| POST | /cms/pages/2026-03/landing-pages/batch/update | Batch update | none |
| POST | /cms/pages/2026-03/landing-pages/clone | Clone page | none |
| POST | /cms/pages/2026-03/landing-pages/schedule | Schedule publishing | none |
| GET | /cms/pages/2026-03/landing-pages/{objectId}/revisions | Get revisions | objectId |
| POST | /cms/pages/2026-03/landing-pages/{objectId}/revisions/{revisionId}/restore | Restore revision | objectId, revisionId |
| GET | /cms/pages/2026-03/landing-pages/folders | List folders | none |
| POST | /cms/pages/2026-03/landing-pages/folders | Create folder | none |
| + multi-language endpoints (attach, detach, create-variation, set-primary, update) | | | |

**Site pages follow the same pattern** under `/cms/pages/2026-03/site-pages/...`

### Key Schemas
- **Page**: {abStatus, abTestId, archivedAt, authorName, campaign, categoryId, contentGroupId, contentTypeCategory, created, currentState, currentlyPublished, domain, id, name, publishDate, slug, state, ...}
- **ContentFolder**: {category, created, deletedAt, id, name, parentFolderId, updated}
- **AbTestCreateRequestVNext**: {contentId, variationName}
- **ContentScheduleRequestVNext**: {id, publishDate}
- **ContentCloneRequestVNext**: {cloneName, id}
- **ContentLanguageVariation**: {archivedInDashboard, created, id, language, name, publishDate, slug, state}
- **BatchInputPage**: {inputs}
- **SetNewLanguagePrimaryRequestVNext**: {id}

### Notes
- Two resource types: `landing-pages` and `site-pages`
- Supports A/B testing, multi-language, draft/publish workflow, revisions, folders (landing pages only)
- Filter via query params: archived, createdAfter, createdAt, createdBefore, limit, property, sort

---

## URL Mappings (Group: CMS)

**Base Path:** `/url-mappings/2026-03/url-mappings`
**Note:** Uses `/url-mappings/` NOT `/cms/url-mappings/`

### Endpoints (4 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /url-mappings/2026-03/url-mappings | List URL mappings | none |
| POST | /url-mappings/2026-03/url-mappings | Create URL mapping | none |
| GET | /url-mappings/2026-03/url-mappings/{id} | Get URL mapping | id |
| DELETE | /url-mappings/2026-03/url-mappings/{id} | Delete URL mapping | id |

### Key Schemas
- **UrlMapping**: {cdnPurgeEmbargoTime, contentGroupId, cosObjectType, created, destination, id, internallyCreated, isActive, isMatchFullUrl, isMatchQueryString, isOnlyAfterNotFound, isPattern, isProtocolAgnostic}

---

## URL Redirects (Group: CMS)

**Base Path:** `/cms/url-redirects/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/cms/url-redirects

### Endpoints (5 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /cms/url-redirects/2026-03 | List redirects | none |
| POST | /cms/url-redirects/2026-03 | Create redirect | none |
| GET | /cms/url-redirects/2026-03/{urlRedirectId} | Get redirect | urlRedirectId |
| DELETE | /cms/url-redirects/2026-03/{urlRedirectId} | Delete redirect | urlRedirectId |
| PATCH | /cms/url-redirects/2026-03/{urlRedirectId} | Update redirect | urlRedirectId |

### Key Schemas
- **UrlMapping**: {created, destination, id, isMatchFullUrl, isMatchQueryString, isOnlyAfterNotFound, isPattern, isProtocolAgnostic, isTrailingSlashOptional, precedence, redirectStyle, routePrefix, updated}
- **UrlMappingCreateRequestBody**: {destination (required), redirectStyle (required), routePrefix (required), isMatchFullUrl, isMatchQueryString, isPattern, precedence}

### Notes
- Has PATCH for partial updates (URL Mappings does not)
- Filter params: after, archived, createdAfter, createdBefore, limit, sort, updatedAfter

---

## Blog Authors (Group: CMS)

**Base Path:** `/cms/blogs/2026-03/authors`
**Docs:** https://developers.hubspot.com/docs/guides/api/cms/blogs/blog-authors

### Endpoints (16 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /cms/blogs/2026-03/authors | List authors | none |
| POST | /cms/blogs/2026-03/authors | Create author | none |
| GET | /cms/blogs/2026-03/authors/{objectId} | Get author | objectId |
| DELETE | /cms/blogs/2026-03/authors/{objectId} | Delete author | objectId |
| PATCH | /cms/blogs/2026-03/authors/{objectId} | Update author | objectId |
| POST | /cms/blogs/2026-03/authors/batch/archive | Batch delete | none |
| POST | /cms/blogs/2026-03/authors/batch/create | Batch create | none |
| POST | /cms/blogs/2026-03/authors/batch/read | Batch read | none |
| POST | /cms/blogs/2026-03/authors/batch/update | Batch update | none |
| GET | /cms/blogs/2026-03/authors/cursor | Cursor-based list | none |
| GET | /cms/blogs/2026-03/authors/cursor/query | Cursor-based search | none |
| POST | /cms/blogs/2026-03/authors/multi-language/attach-to-lang-group | Attach to lang group | none |
| POST | /cms/blogs/2026-03/authors/multi-language/create-language-variation | Create language variation | none |
| POST | /cms/blogs/2026-03/authors/multi-language/detach-from-lang-group | Detach from lang group | none |
| PUT | /cms/blogs/2026-03/authors/multi-language/set-new-lang-primary | Set primary language | none |
| POST | /cms/blogs/2026-03/authors/multi-language/update-languages | Update languages | none |

### Key Schemas
- **BlogAuthor**: {avatar, bio, created, deletedAt, displayName, email, facebook, fullName, id, language, linkedin, name, slug, translatedFromId, twitter}
- **BatchInputBlogAuthor**: {inputs}
- **SetNewLanguagePrimaryRequestVNext**: {id}
- **AttachToLangPrimaryRequestVNext**: {id, language, primaryId, primaryLanguage}

---

## Blog Posts (Group: CMS)

**Base Path:** `/cms/blogs/2026-03/posts`
**Docs:** https://developers.hubspot.com/docs/guides/api/cms/blogs/blog-posts

### Endpoints (26 total — same structure as Authors PLUS draft/publish/revisions/schedule/clone)
Key additional endpoints:
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /cms/blogs/2026-03/posts/{objectId}/draft | Get draft | objectId |
| PATCH | /cms/blogs/2026-03/posts/{objectId}/draft | Update draft | objectId |
| POST | /cms/blogs/2026-03/posts/{objectId}/draft/push-live | Publish draft | objectId |
| POST | /cms/blogs/2026-03/posts/{objectId}/draft/reset | Reset draft | objectId |
| GET | /cms/blogs/2026-03/posts/{objectId}/revisions | Get revisions | objectId |
| POST | /cms/blogs/2026-03/posts/{objectId}/revisions/{revisionId}/restore | Restore revision | objectId, revisionId |
| POST | /cms/blogs/2026-03/posts/clone | Clone post | none |
| POST | /cms/blogs/2026-03/posts/schedule | Schedule publication | none |

### Key Schemas
- **BlogPost**: {abStatus, abTestId, archivedAt, archivedInDashboard, authorName, blogAuthorId, campaign, categoryId, contentGroupId, currentState, currentlyPublished, id, name, publishDate, slug, ...}
- **ContentScheduleRequestVNext**: {id, publishDate}
- **ContentCloneRequestVNext**: {cloneName, id}

---

## Blog Settings (Group: CMS)

**Base Path:** `/cms/blog-settings/2026-03/settings`

### Endpoints (9 total — mostly READ-ONLY for blog entities)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /cms/blog-settings/2026-03/settings | List blogs | none |
| GET | /cms/blog-settings/2026-03/settings/{blogId} | Get blog | blogId |
| GET | /cms/blog-settings/2026-03/settings/{blogId}/revisions | Get revisions | blogId |
| GET | .../revisions/{revisionId} | Get revision | blogId, revisionId |
| POST | /cms/blog-settings/2026-03/settings/multi-language/... | Multi-language ops | varies |

### Key Schemas
- **Blog**: {absoluteUrl, allowComments, created, deletedAt, description, htmlTitle, id, language, listingPageId, name, publicTitle, slug, translatedFromId}
- **BlogVersion**: {id, object, updatedAt, user}

### Notes
- Blog entities themselves are read-only — no create/update/delete for blogs via this API
- Multi-language management (attach/detach/set-primary/update) is available

---

## HubDB (Group: CMS)

**Base Path:** `/cms/hubdb/2026-03`

### Endpoints (31 total — tables + rows with draft/publish workflow)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /cms/hubdb/2026-03/tables | List published tables | none |
| POST | /cms/hubdb/2026-03/tables | Create table | none |
| GET | /cms/hubdb/2026-03/tables/draft | List draft tables | none |
| GET | /cms/hubdb/2026-03/tables/{tableIdOrName} | Get published table | tableIdOrName |
| DELETE | /cms/hubdb/2026-03/tables/{tableIdOrName} | Archive table | tableIdOrName |
| GET | /cms/hubdb/2026-03/tables/{tableIdOrName}/draft | Get draft table | tableIdOrName |
| PATCH | /cms/hubdb/2026-03/tables/{tableIdOrName}/draft | Update draft table | tableIdOrName |
| POST | /cms/hubdb/2026-03/tables/{tableIdOrName}/draft/clone | Clone table | tableIdOrName |
| GET | /cms/hubdb/2026-03/tables/{tableIdOrName}/draft/export | Export draft | tableIdOrName |
| POST | /cms/hubdb/2026-03/tables/{tableIdOrName}/draft/import | Import data | tableIdOrName |
| POST | /cms/hubdb/2026-03/tables/{tableIdOrName}/draft/publish | Publish table | tableIdOrName |
| POST | /cms/hubdb/2026-03/tables/{tableIdOrName}/draft/reset | Reset draft | tableIdOrName |
| GET | /cms/hubdb/2026-03/tables/{tableIdOrName}/export | Export published | tableIdOrName |
| GET | /cms/hubdb/2026-03/tables/{tableIdOrName}/rows | List rows | tableIdOrName |
| POST | /cms/hubdb/2026-03/tables/{tableIdOrName}/rows | Add row | tableIdOrName |
| POST | /cms/hubdb/2026-03/tables/{tableIdOrName}/rows/batch/read | Batch read rows | tableIdOrName |
| GET | /cms/hubdb/2026-03/tables/{tableIdOrName}/rows/draft | Get draft rows | tableIdOrName |
| POST | .../rows/draft/batch/clone | Clone rows batch | tableIdOrName |
| POST | .../rows/draft/batch/create | Create rows batch | tableIdOrName |
| POST | .../rows/draft/batch/purge | Delete rows | tableIdOrName |
| POST | .../rows/draft/batch/read | Read draft rows batch | tableIdOrName |
| POST | .../rows/draft/batch/replace | Replace rows batch | tableIdOrName |
| POST | .../rows/draft/batch/update | Update rows batch | tableIdOrName |
| GET | /cms/hubdb/2026-03/tables/{tableIdOrName}/rows/{rowId} | Get row | rowId, tableIdOrName |
| GET | .../rows/{rowId}/draft | Get draft row | rowId, tableIdOrName |
| PUT | .../rows/{rowId}/draft | Replace row | rowId, tableIdOrName |
| DELETE | .../rows/{rowId}/draft | Delete row | rowId, tableIdOrName |
| PATCH | .../rows/{rowId}/draft | Update row | rowId, tableIdOrName |
| POST | .../rows/{rowId}/draft/clone | Clone row | rowId, tableIdOrName |
| POST | /cms/hubdb/2026-03/tables/{tableIdOrName}/unpublish | Unpublish table | tableIdOrName |
| DELETE | /cms/hubdb/2026-03/tables/{tableIdOrName}/versions/{versionId} | Delete version | tableIdOrName, versionId |

### Key Schemas
- **HubDbTableV3**: {allowChildTables, allowPublicApiAccess, columnCount, columns, createdAt, createdBy, deleted, id, label, name, published}
- **Column**: {createdAt, deleted, description, foreignColumnId, foreignIds, foreignTableId, id, label, name, options, type}
- **HubDbTableRowV3**: {childTableId, createdAt, id, name, path, publishedAt, updatedAt, values}
- **HubDbTableRowV3Request**: {childTableId, displayIndex, name, path, values (required)}
- **HubDbTableCloneRequest**: {copyRows, isHubspotDefined, newLabel, newName}
- **ImportResult**: {duplicateRows, errors, rowLimitExceeded, rowsImported}

### Notes
- Unique draft/publish workflow: tables + rows must be published before appearing in live content
- Tables referenced by ID or name
- Import/export functionality for table data
- Foreign keys and parent-child table relationships supported

---

## Site Search (Group: CMS)

**Base Path:** `/cms/site-search/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/cms/site-search

### Endpoints (2 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /cms/site-search/2026-03/indexed-data/{contentId} | Get indexed properties | contentId |
| GET | /cms/site-search/2026-03/search | Search site | none |

### Key Schemas
- **ContentSearchResult**: {authorFullName, category, combinedId, contentType, description, domain, id, language, publishedDate, score, subcategory}
- **PublicSearchResults**: {limit, offset, page, results, searchTerm, total}
- **IndexedData**: {fields, id, type}

### Notes
- Optional search params: analytics, autocomplete, boostLimit, boostRecent, domain, groupId, hubdbQuery, language, limit, offset, type

---

## Source Code (Group: CMS)

**Base Path:** `/cms/source-code/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/cms/source-code

### Endpoints (8 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /cms/source-code/2026-03/extract/async | Extract zip file | none |
| GET | /cms/source-code/2026-03/extract/async/tasks/{taskId}/status | Get extraction status | taskId |
| GET | /cms/source-code/2026-03/{environment}/content/{path} | Download file | environment, path |
| PUT | /cms/source-code/2026-03/{environment}/content/{path} | Create or update file | environment, path |
| POST | /cms/source-code/2026-03/{environment}/content/{path} | Create file | environment, path |
| DELETE | /cms/source-code/2026-03/{environment}/content/{path} | Delete file | environment, path |
| GET | /cms/source-code/2026-03/{environment}/metadata/{path} | Get file metadata | environment, path |
| POST | /cms/source-code/2026-03/{environment}/validate/{path} | Validate file | environment, path |

### Key Schemas
- **AssetFileMetadata**: {archivedAt, children, createdAt, folder, hash, id, name, updatedAt}
- **FileExtractRequest**: {path}
- **ActionResponse**: {completedAt, links, requestedAt, startedAt, status}

### Notes
- Manages files in HubSpot CMS developer file system
- `{environment}`: draft or live
- Async zip extraction with status polling
- Path-based file operations

---

## Blog Tags (Group: CMS)

**Base Path:** `/cms/blogs/2026-03/tags`
**Docs:** https://developers.hubspot.com/docs/guides/api/cms/blogs/blog-tags

### Endpoints (16 total — same structure as Authors)
(Same multi-language + batch + cursor-based pagination pattern)

### Key Schemas
- **Tag**: {created, deletedAt, id, language, name, slug, translatedFromId, updated}
- **BatchInputTag**: {inputs}

### Notes
- Simple schema: name, slug, language, translatedFromId
- `description` property deprecated in V3
- Default pagination limit: 100
- Sort fields: name, createdAt (default), updatedAt

---

## Domains (Group: CMS) — READ-ONLY

**Base Path:** `/cms/domains/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/cms/domains

### Endpoints (2 total — READ-ONLY)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /cms/domains/2026-03 | List domains | none |
| GET | /cms/domains/2026-03/{domainId} | Get domain | domainId |

### Key Schemas
- **Domain**: {correctCname, created, domain, id, isResolving, isSslEnabled, isSslOnly, isUsedForBlogPost, isUsedForEmail, isUsedForKnowledge, isUsedForLandingPage, isUsedForSitePage, manuallyMarkedAsResolving, primaryBlogPost, primaryEmail, primarySitePage}

### Notes
- READ-ONLY — no create, update, or delete
- Filter: after, archived, createdAfter, createdBefore, limit, sort, updatedAfter

---

## Media Bridge (Group: CMS)

**Base Path:** `/media-bridge/2026-03/{appId}`
**Note:** Uses `/media-bridge/` NOT `/cms/media-bridge/`
**Docs:** https://developers.hubspot.com/docs/guides/api/cms/media-bridge

### Endpoints (~32 total — complex app-specific API)
Key endpoint groups:
- Event tracking: `POST /events/attention-span`, `POST /events/media-played`, `POST /events/media-played-percent`
- Property management: `GET/POST /{appId}/properties/{objectType}` + batch ops + groups
- Schema management: `GET/PATCH /{appId}/schemas/{objectType}` + associations
- Settings: `PUT /{appId}/settings`, event-visibility, object-definitions, oembed-domains, register

### Key Schemas
- **ObjectTypeDefinition**: {allowsSensitiveProperties, archived, description, fullyQualifiedName, id, labels, name, objectTypeId}
- **PropertyGroup**: {archived, displayOrder, label, name}
- **AssociationDefinitionEgg**: {fromObjectTypeId, name, toObjectTypeId}

### Notes
- Different paradigm: media event tracking + property management + app settings
- `{appId}` in path for most operations
- Event types: attention-span, media-played, media-played-percent (quartile)
- Property management similar to CRM properties pattern

---

## Path Prefix Summary

| Category | Path Prefix |
|----------|-------------|
| CMS Content Audit | /cms/audit-logs/2026-03 |
| Landing Pages | /cms/pages/2026-03/landing-pages |
| Site Pages | /cms/pages/2026-03/site-pages |
| URL Mappings | /url-mappings/2026-03/url-mappings |
| URL Redirects | /cms/url-redirects/2026-03 |
| Blog Authors | /cms/blogs/2026-03/authors |
| Blog Posts | /cms/blogs/2026-03/posts |
| Blog Settings | /cms/blog-settings/2026-03/settings |
| Blog Tags | /cms/blogs/2026-03/tags |
| HubDB | /cms/hubdb/2026-03 |
| Site Search | /cms/site-search/2026-03 |
| Source Code | /cms/source-code/2026-03 |
| Domains | /cms/domains/2026-03 |
| Media Bridge | /media-bridge/2026-03/{appId} |

## Read-Only APIs
- **Domains**: GET only
- **Blog Settings**: GET only (for blog entities)
