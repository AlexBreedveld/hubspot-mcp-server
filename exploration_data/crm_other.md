# CRM Other — Users, Partner Clients, Partner Services, Origins

## Users (Group: CRM)

**Base Path:** `/crm/v3/objects/users`
**Docs:** https://developers.hubspot.com/docs/guides/api/settings/users/user-details

### Endpoints (11 total — standard CRM object pattern)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/v3/objects/users | List users | none |
| POST | /crm/v3/objects/users | Create a user | none |
| POST | /crm/v3/objects/users/batch/archive | Archive batch | none |
| POST | /crm/v3/objects/users/batch/create | Create batch | none |
| POST | /crm/v3/objects/users/batch/read | Read batch | none |
| POST | /crm/v3/objects/users/batch/update | Update batch | none |
| POST | /crm/v3/objects/users/batch/upsert | Upsert batch | none |
| POST | /crm/v3/objects/users/search | Search | none |
| GET | /crm/v3/objects/users/{userId} | Read | userId |
| DELETE | /crm/v3/objects/users/{userId} | Archive | userId |
| PATCH | /crm/v3/objects/users/{userId} | Update | userId |

### Notes
- Standard CRM Object pattern
- `id` and `hs_object_id` are the same — represent user only in current HubSpot account
- Settable properties: hs_additional_phone, hs_availability_status, hs_job_title, hs_standard_time_zone, hs_working_hours
- Working hours format: stringified JSON `"[{\"days\":\"VALUE\",\"startMinute\":number,\"endMinute\":number}]"`
- Valid day values: MONDAY_TO_FRIDAY, SATURDAY_SUNDAY, EVERY_DAY, MONDAY–SUNDAY individually
- Must set `hs_standard_time_zone` (TZ identifier like "America/New_York") before working hours
- Language skills: da, de, en, es, fr, it, nl, no, pl, ptbr, fi, sv, zhtw, ja

---

## Partner Clients (Group: CRM)

**Base Path:** `/crm/v3/objects/partner_clients`

### Endpoints (9 total — READ + UPDATE only, no create/archive)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/v3/objects/partner_clients | List | none |
| POST | /crm/v3/objects/partner_clients/batch/read | Batch read | none |
| POST | /crm/v3/objects/partner_clients/batch/update | Batch update | none |
| POST | /crm/v3/objects/partner_clients/search | Search | none |
| GET | /crm/v3/objects/partner_clients/{partnerClientId} | Read | partnerClientId |
| PATCH | /crm/v3/objects/partner_clients/{partnerClientId} | Update | partnerClientId |
| GET | .../associations/{toObjectType} | List associations | partnerClientId, toObjectType |
| PUT | .../associations/{toObjectType}/{toObjectId}/{associationType} | Associate | all |
| DELETE | .../associations/{toObjectType}/{toObjectId}/{associationType} | Remove association | all |

### Notes
- READ + UPDATE only — no create or archive endpoints
- CRM object representing client accounts managed by partners

---

## Partner Services (Group: CRM)

**Base Path:** `/crm/v3/objects/partner_services`

### Endpoints (9 total — same pattern as Partner Clients)

### Notes
- READ + UPDATE only — no create or archive endpoints
- Nearly identical structure to Partner Clients

---

## Origins (Group: Meta)

**Base Path:** `/meta/network-origins/2026-03`

### Endpoints (2 total — READ-ONLY)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /meta/network-origins/2026-03/ip-ranges | Get IP ranges | none |
| GET | /meta/network-origins/2026-03/ip-ranges/simple | Get simple IP range list | none |

### Key Schemas
- **IpRange**: {cidr, description, direction, service}

### Notes
- Retrieve HubSpot IP address ranges for allowlisting/firewall configuration
- READ-ONLY — no authentication complexity
- `direction`: inbound or outbound
- `service`: which HubSpot service this range belongs to
- No pagination
