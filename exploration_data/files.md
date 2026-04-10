# Files & Scheduler API Exploration

## Files (Group: Files)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /files/2026-03/files | Upload file | none |
| POST | /files/2026-03/files/import-from-url/async | Import file from URL | none |
| GET | /files/2026-03/files/import-from-url/async/tasks/{taskId}/status | Check import status | taskId |
| GET | /files/2026-03/files/search | Search files | none |
| GET | /files/2026-03/files/stat/{path} | Retrieve file by path | path |
| GET | /files/2026-03/files/{fileId} | Retrieve file by ID | fileId |
| PUT | /files/2026-03/files/{fileId} | Replace file | fileId |
| DELETE | /files/2026-03/files/{fileId} | Delete file by ID | fileId |
| PATCH | /files/2026-03/files/{fileId} | Update file properties | fileId |
| DELETE | /files/2026-03/files/{fileId}/gdpr-delete | GDPR-delete file | fileId |
| GET | /files/2026-03/files/{fileId}/signed-url | Get signed URL for private file | fileId |
| POST | /files/2026-03/folders | Create folder | none |
| GET | /files/2026-03/folders/search | Search folders | none |
| POST | /files/2026-03/folders/update/async | Update folder properties | none |
| GET | /files/2026-03/folders/update/async/tasks/{taskId}/status | Check folder update status | taskId |
| GET | /files/2026-03/folders/{folderId} | Retrieve folder by ID | folderId |
| DELETE | /files/2026-03/folders/{folderId} | Delete folder by ID | folderId |
| PATCH | /files/2026-03/folders/{folderId} | Update folder properties by ID | folderId |
| GET | /files/2026-03/folders/{folderPath} | Retrieve folder by path | folderPath |
| DELETE | /files/2026-03/folders/{folderPath} | Delete folder by path | folderPath |

### Key Schemas
- File: {access, archived, archivedAt, createdAt, defaultHostingUrl, encoding, expiresAt, extension, ...}
- FileStat: {file, folder}
- FileUpdateInput: {access, clearExpires, expiresAt, isUsableInContent, name, parentFolderId, parentFolderPath}
- ImportFromUrlInput: {access, duplicateValidationScope, duplicateValidationStrategy, expiresAt, folderId, folderPath, name, overwrite}
- ImportFromUrlTaskLocator: {id, links}
- Folder: {archived, archivedAt, createdAt, id, name, parentFolderId, path, updatedAt}
- FolderInput: {name, parentFolderId, parentPath}
- FolderUpdateInput: {name, parentFolderId}
- FolderUpdateInputWithId: {id, name, parentFolderId}
- SignedUrl: {expiresAt, extension, height, name, size, type, url, width}
- CollectionResponseFile: {paging, results}
- CollectionResponseFolder: {paging, results}
- FileActionResponse: {completedAt, errors, links, numErrors, requestedAt, result, startedAt, status}
- FolderActionResponse: {completedAt, errors, links, numErrors, requestedAt, result, startedAt, status}

### Notes from Documentation
- File upload uses multipart/form-data POST to /files/v3/files
- Required fields: file (the file) and options JSON with access (PUBLIC_INDEXABLE, PUBLIC_NOT_INDEXABLE, PRIVATE)
- Upload options: folderId OR folderPath (not both), fileName, charsetHunch
- ttl option: minimum 1 day, maximum 1 year; file permanently deleted after TTL expires
- Duplicate validation: duplicateValidationScope (ENTIRE_PORTAL, EXACT_FOLDER, NONE) and duplicateValidationStrategy (REJECT, RETURN_EXISTING, NONE)
- Import from URL is async - returns taskId for status checking
- Folder updates are async - returns taskId for status checking
- GDPR delete permanently removes content within 7 days
- Signed URLs available for private files via GET /files/{fileId}/signed-url
- Search endpoint available for finding files
- v3 changes: all uploaded files visible in dashboard, no hidden files, single file upload only
- Recommended to upload files into a folder, not the root directory

---

## Meetings (Group: Scheduler)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /scheduler/2026-03/meetings/calendar | Create a new calendar meeting event | organizerUserId |
| GET | /scheduler/2026-03/meetings/meeting-links | Get meeting scheduling pages | none |
| POST | /scheduler/2026-03/meetings/meeting-links/book | Book a meeting | none |
| GET | /scheduler/2026-03/meetings/meeting-links/book/availability-page/{slug} | Get availability for a meeting | slug, timezone |
| GET | /scheduler/2026-03/meetings/meeting-links/book/{slug} | List booking information | slug, timezone |

### Key Schemas
- ExternalCalendarMeetingEventCreateRequest: {associations, emailReminderSchedule, properties, timezone}
- ExternalCalendarMeetingEventCreateProperties: {hs_activity_type, hs_attachment_ids, hs_attendee_owner_ids, hs_internal_meeting_notes, hs_meeting_body, hs_meeting_end_time, hs_meeting_location, hs_meeting_location_type, ...}
- ExternalMeetingBooking: {duration, email, firstName, formFields, lastName, legalConsentResponses, likelyAvailableUserIds, locale, ...}
- ExternalMeetingAvailability: {endMillisUtc, startMillisUtc}
- ExternalMeetingsLinkSettings: {availability, customAvailabilityEndDate, customAvailabilityStartDate, displayInfo, durations, formFields, guestSettings, language, ...}
- ExternalBookingInfo: {allUsersBusyTimes, brandingMetadata, customParams, isOffline, linkAvailability, linkId, linkType}
- ExternalLinkAvailability: {hasMore, linkAvailabilityByDuration}
- ExternalMeetingsUser: {calendarProvider, id, isSalesStarter, userId, userProfile}
- ExternalUserProfile: {email, firstName, fullName, lastName}
- ExternalCalenderMeetingEventResponse: {createdAt, id, lastUpdatedAt, properties}
- CollectionResponseWithTotalExternalLinkMetadata: {paging, results, total}
- ExternalBrandingMetadata: {accent2Color, accentColor, companyAddressLine1, companyAddressLine2, companyAvatar, companyCity, companyCountry, companyDomain, ...}
- ExternalEmailReminderSchedule: {reminders, shouldIncludeInviteDescription}
- ExternalReminder: {numberOfTimeUnits, timeUnit}
- ExternalValidatedFormField: {fieldType, isCustom, label, name, translatedLabel, value, valueLabel}
- ExternalGuestSettings: {canAddGuests, maxGuestCount}
- ExternalLinkFormField: {fieldType, isCustom, isRequired, label, name, options, type}

### Notes from Documentation
- This is the Scheduler API (meeting links/booking), NOT the CRM Meetings (engagements) API
- CRM Meetings (engagements) API is at /crm/v3/objects/meetings - it logs past meetings on CRM records
- Required scope for CRM meetings: crm.objects.contacts.read or crm.objects.contacts.write
- Calendar meeting creation requires organizerUserId query parameter
- Booking availability requires slug and timezone query parameters
- Booking a meeting uses POST with ExternalMeetingBooking schema
- Meeting link settings include availability rules, form fields, guest settings, branding
- CRM meeting properties: hs_timestamp (required), hs_meeting_title, hs_meeting_body, hs_meeting_location, hs_meeting_start_time, hs_meeting_end_time, hs_meeting_outcome, hs_activity_type, hs_attachment_ids
- Meeting outcomes: SCHEDULED, COMPLETED, RESCHEDULED, NO_SHOW, CANCELED
- CRM meeting associations use associationTypeId (e.g., 200 for contact-to-meeting)
- The Scheduler API focuses on meeting links and booking, while CRM Meetings API handles engagement records
