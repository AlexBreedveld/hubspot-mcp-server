# CRM Core Objects A — Companies, Contacts, Deals, Tickets, Products, Line Items, Quotes, Orders, Invoices, Leads

## Common Pattern (ALL 10 objects)

All use 2026-03 version. Base path: `/crm/objects/2026-03/{object_type}`
Standard operations: List (GET), Create (POST), Read (GET /{id}), Update (PATCH /{id}), Archive (DELETE /{id}), Batch CRUD, Search, Merge (some), Associations.
Shared schemas: SimplePublicObject, SimplePublicObjectInput, SimplePublicObjectInputForCreate, PublicObjectSearchRequest, Filter, FilterGroup, BatchInput/Response wrappers, CollectionResponseWithTotalSimplePublicObject.

DELETE = archive to recycling bin (not permanent). Batch limit: 100 per request.

---

## Companies (Group: CRM)

**Base Path:** `/crm/objects/2026-03/companies`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/companies

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/objects/2026-03/companies | List companies | none |
| POST | /crm/objects/2026-03/companies | Create | none |
| POST | /crm/objects/2026-03/companies/batch/archive | Archive batch | none |
| POST | /crm/objects/2026-03/companies/batch/create | Create batch | none |
| POST | /crm/objects/2026-03/companies/batch/read | Read batch | none |
| POST | /crm/objects/2026-03/companies/batch/update | Update batch | none |
| POST | /crm/objects/2026-03/companies/batch/upsert | Upsert batch | none |
| POST | /crm/objects/2026-03/companies/merge | Merge two companies | none |
| POST | /crm/objects/2026-03/companies/search | Search | none |
| GET | /crm/objects/2026-03/companies/{companyId} | Read | companyId |
| DELETE | /crm/objects/2026-03/companies/{companyId} | Archive | companyId |
| PATCH | /crm/objects/2026-03/companies/{companyId} | Update | companyId |
| PUT | /crm/objects/2026-03/{fromObjectType}/{fromObjectId}/associations/default/{toObjectType}/{toObjectId} | Default association | fromObjectId, fromObjectType, toObjectId, toObjectType |
| PUT | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} | Create association | objectId, objectType, toObjectId, toObjectType |
| DELETE | /crm/objects/2026-03/{objectType}/{objectId}/associations/{toObjectType}/{toObjectId} | Remove association | objectId, objectType, toObjectId, toObjectType |

### Key Schemas
- **SimplePublicObject**: {id, properties, propertiesWithHistory, createdAt, updatedAt, archived, archivedAt, url}
- **SimplePublicObjectInputForCreate**: {properties, associations}
- **SimplePublicObjectInput**: {properties}
- **PublicMergeInput**: {objectIdToMerge, primaryObjectId}
- **PublicObjectSearchRequest**: {after, filterGroups, limit, properties, query, sorts}
- **Filter**: {highValue, operator, propertyName, value, values} — required: operator, propertyName
- **FilterGroup**: {filters}

### Notes
- Scope: `crm.objects.companies.read` / `crm.objects.companies.write`
- Use `domain` as primary unique identifier for dedup
- `lifecyclestage` values use internal names not labels
- Has MERGE endpoint

---

## Contacts (Group: CRM)

**Base Path:** `/crm/objects/2026-03/contacts`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/contacts

### Endpoints — same as Companies PLUS:
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /crm/objects/2026-03/contacts/gdpr-delete | GDPR delete | none |

(Full CRUD + batch + search + merge + gdpr-delete + 3 association endpoints = 16 total)

### Key Schemas — same as Companies PLUS:
- **PublicGdprDeleteInput**: {idProperty, objectId}

### Notes
- Scope: `crm.objects.contacts.read` / `crm.objects.contacts.write`
- Create requires at least: `email`, `firstname`, or `lastname`
- `email` recommended as primary unique identifier
- **UNIQUE**: Has GDPR delete endpoint and MERGE endpoint
- Upsert with email as idProperty doesn't support partial upserts

---

## Deals (Group: CRM)

**Base Path:** `/crm/objects/2026-03/0-3` ← USES INTERNAL ID NOT "deals"
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/deals

### Endpoints — same pattern as Companies (15 total: CRUD + batch + merge + search + 3 association)
(Uses `{dealId}` as ID param in paths)

### Notes
- **CRITICAL GOTCHA**: Path uses `0-3` not `deals`
- Create should include `dealname`, `dealstage`, `pipeline`
- Must use internal IDs for `dealstage` and `pipeline` (not labels)
- Has MERGE endpoint

---

## Tickets (Group: CRM)

**Base Path:** `/crm/objects/2026-03/tickets`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/tickets

15 endpoints: full CRUD + batch + merge + search + 3 association (same as Companies).
Has MERGE endpoint.

---

## Products (Group: CRM)

**Base Path:** `/crm/objects/2026-03/products`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/products

14 endpoints: CRUD + batch + search + 3 association. **NO merge.**
Uses `{productId}` as ID param.

---

## Line Items (Group: CRM)

**Base Path:** `/crm/objects/2026-03/line_items`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/line-items

14 endpoints: CRUD + batch + search + 3 association. **NO merge.**
Uses `{lineItemId}` as ID param.

### Notes
- Scope: `crm.objects.line_items.read` / `crm.objects.line_items.write`
- Line items belong to ONE parent object — shared line items cause cascading deletes
- `price` property cannot be negative
- Include `hs_product_id` to link to existing product
- Include `hs_tax_rate_group_id` in properties to apply tax

---

## Quotes (Group: CRM)

**Base Path:** `/crm/objects/2026-03/quotes`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/quotes

14 endpoints: CRUD + batch + search + 3 association. **NO merge.**
Uses `{quoteId}` as ID param.

---

## Orders (Group: CRM)

**Base Path:** `/crm/objects/2026-03/orders`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/orders

14 endpoints: CRUD + batch + search + 3 association. **NO merge.**
Uses `{orderId}` as ID param.

---

## Invoices (Group: CRM)

**Base Path:** `/crm/objects/2026-03/invoices`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/invoices

14 endpoints: CRUD + batch + search + 3 association. **NO merge.**
Uses `{invoiceId}` as ID param.

---

## Leads (Group: CRM)

**Base Path:** `/crm/objects/2026-03/leads`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/objects/leads

14 endpoints: CRUD + batch + search + 3 association. **NO merge.**
Uses `{leadsId}` as ID param.

---

## Merge Availability Summary

| Object | Has Merge | Has GDPR Delete |
|--------|-----------|-----------------|
| Companies | ✅ | ❌ |
| Contacts | ✅ | ✅ |
| Deals | ✅ | ❌ |
| Tickets | ✅ | ❌ |
| Products | ❌ | ❌ |
| Line Items | ❌ | ❌ |
| Quotes | ❌ | ❌ |
| Orders | ❌ | ❌ |
| Invoices | ❌ | ❌ |
| Leads | ❌ | ❌ |

## MCP Tool Naming Convention
- `hubspot_companies_list`, `hubspot_companies_create`, `hubspot_companies_get`, `hubspot_companies_update`, `hubspot_companies_delete`
- `hubspot_companies_batch_create`, `hubspot_companies_batch_read`, `hubspot_companies_batch_update`, `hubspot_companies_batch_archive`, `hubspot_companies_batch_upsert`
- `hubspot_companies_search`, `hubspot_companies_merge`
- `hubspot_contacts_gdpr_delete` (unique to contacts)
