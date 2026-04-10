# CRM Extensions — Timeline, Calling Extensions, Video Conferencing, CRM Cards, Feature Flags, App Uninstalls

## Timeline (Group: CRM)

**Base Path:** `/integrators/timeline/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/extensions/timeline

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /integrators/timeline/2026-03/events | Send timeline event (single) | none |
| POST | /integrators/timeline/2026-03/events/batch | Create multiple events in batch | none |
| POST | /integrators/timeline/2026-03/types/projects | Create event types (project-based) | none |

### Key Schemas
- **AppEventOccurrence**: {domain, email, eventTypeName, extraData, id, objectId, objectTypeFullyQualifiedName, properties, timelineIFrame, timestamp}
- **BatchInputAppEventOccurrence**: {inputs}
- **TimelineEventIFrame**: {headerLabel, height, linkLabel, url, width}
- **DeveloperQualifiedSymbol**: {developerSymbol, projectName}

### Notes
- **Authentication**: Cannot use developer API keys or private app tokens — requires OAuth access token
- **Rate Limits**: Up to 750 event templates per app, 500 tokens per event template
- **Event Instance Size Limits**: 500 bytes for event ID, 510 KB per property/token, 1 MB total per event instance
- **Token Types**: string, number, enumeration, date (milliseconds Unix time)
- **Legacy Deprecation**: v1/v3 timeline APIs only for existing partners — new apps use developer platform

---

## Calling Extensions (Group: CRM)

**Base Path:** `/crm/extensions/calling/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/extensions/calling-sdk

### Endpoints (13 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /crm/extensions/calling/2026-03/inbound-call | Submit inbound call details | none |
| POST | /crm/extensions/calling/2026-03/recordings/ready | Mark recording as ready | none |
| GET | /crm/extensions/calling/2026-03/{appId}/settings | Get calling settings | appId |
| POST | /crm/extensions/calling/2026-03/{appId}/settings | Create calling settings | appId |
| DELETE | /crm/extensions/calling/2026-03/{appId}/settings | Delete calling settings | appId |
| PATCH | /crm/extensions/calling/2026-03/{appId}/settings | Update calling settings | appId |
| GET | /crm/extensions/calling/2026-03/{appId}/settings/channel-connection | Get channel connection settings | appId |
| POST | /crm/extensions/calling/2026-03/{appId}/settings/channel-connection | Create channel connection | appId |
| DELETE | /crm/extensions/calling/2026-03/{appId}/settings/channel-connection | Remove channel connection | appId |
| PATCH | /crm/extensions/calling/2026-03/{appId}/settings/channel-connection | Update channel connection | appId |
| GET | /crm/extensions/calling/2026-03/{appId}/settings/recording | Get recording settings | appId |
| POST | /crm/extensions/calling/2026-03/{appId}/settings/recording | Create recording settings | appId |
| PATCH | /crm/extensions/calling/2026-03/{appId}/settings/recording | Update recording settings | appId |

### Key Schemas
- **SettingsRequest**: {height, isReady, name, supportsCustomObjects, supportsInboundCalling, url, usesCallingWindow, width}
- **SettingsResponse**: {createdAt, height, isReady, name, supportsCustomObjects, supportsInboundCalling, updatedAt, url}
- **CompletedThirdPartyCallRequest**: {callStartedTimestamp, createEngagement, durationSeconds, externalCallId, finalCallStatus, fromNumber, potentialRecipientUserIds, toNumber, userId}
- **MarkRecordingAsReadyRequest**: {engagementId}
- **RecordingSettingsRequest**: {urlToRetrieveAuthedRecording}

### Notes
- Auth: developer API key (hapikey) for settings endpoints
- `supportsInboundCalling` field enables inbound call handling
- Separate settings for channel connections and recording

---

## Video Conferencing Extension (Group: CRM)

**Base Path:** `/crm/v3/extensions/videoconferencing`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/extensions/video-conferencing

### Endpoints (3 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/v3/extensions/videoconferencing/settings/{appId} | Get settings | appId |
| PUT | /crm/v3/extensions/videoconferencing/settings/{appId} | Create or update settings | appId |
| DELETE | /crm/v3/extensions/videoconferencing/settings/{appId} | Delete settings | appId |

### Key Schemas
- **ExternalSettings**: {createMeetingUrl, deleteMeetingUrl, fetchAccountsUri, updateMeetingUrl, userVerifyUrl}

### Notes
- Auth: developer API key (hapikey query parameter)
- Webhook architecture: HubSpot sends webhooks to configured URLs when meetings are created/updated/deleted
- `createMeetingUrl` required; others optional
- All webhook URLs must use HTTPS
- Webhooks are HMAC-signed using app's client secret
- Create Meeting Webhook Response must return: `{conferenceId, conferenceUrl, conferenceDetails}`

---

## Public App CRM Cards (Group: CRM) — DEPRECATED

**Base Path:** `/crm/v3/extensions/cards-dev`
**Docs:** https://developers.hubspot.com/docs/guides/api/crm/extensions/crm-cards

### Endpoints (7 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /crm/v3/extensions/cards-dev/sample-response | Get sample response | none |
| GET | /crm/v3/extensions/cards-dev/{appId} | Get all cards | appId |
| POST | /crm/v3/extensions/cards-dev/{appId} | Create a card | appId |
| POST | /crm/v3/extensions/cards-dev/{appId}/views/migrate | Migrate views | appId |
| GET | /crm/v3/extensions/cards-dev/{appId}/{cardId} | Get a card | appId, cardId |
| DELETE | /crm/v3/extensions/cards-dev/{appId}/{cardId} | Delete a card | appId, cardId |
| PATCH | /crm/v3/extensions/cards-dev/{appId}/{cardId} | Update a card | appId, cardId |

### Key Schemas
- **CardCreateRequest**: {actions, display, fetch, title}
- **CardFetchBody**: {cardType, objectTypes, serverlessFunction, targetUrl}
- **PublicCardResponse**: {actions, auditHistory, createdAt, display, fetch, id, title, updatedAt}
- **ActionHookActionBody**: {confirmation, httpMethod, label, propertyNamesIncluded, type, url}
- **IFrameActionBody**: {height, label, propertyNamesIncluded, type, url, width}

### Notes
- **⚠️ DEPRECATED**: Legacy CRM cards no longer supported from June 16, 2025; officially deprecated Oct 31, 2026
- For legacy public apps NOT on the developer platform
- Card property data types: CURRENCY, DATE, DATETIME, EMAIL, LINK, NUMERIC, STATUS, STRING
- Action types: IFRAME (modal), ACTION_HOOK (server-side), CONFIRMATION_ACTION_HOOK

---

## Public App Feature Flags V3 (Group: CRM)

**Base Path:** `/feature-flags/v3`
**Docs:** https://developers.hubspot.com/docs/guides/crm/public-apps/migrate-a-public-app-to-projects

### Endpoints (10 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /feature-flags/v3/{appId}/flags/all | Get all flags | appId |
| GET | /feature-flags/v3/{appId}/flags/{flagName} | Get a flag | appId, flagName |
| PUT | /feature-flags/v3/{appId}/flags/{flagName} | Set a flag | appId, flagName |
| DELETE | /feature-flags/v3/{appId}/flags/{flagName} | Delete a flag | appId, flagName |
| GET | /feature-flags/v3/{appId}/flags/{flagName}/portals | List portals with flag | appId, flagName |
| POST | /feature-flags/v3/{appId}/flags/{flagName}/portals/batch/delete | Batch delete portal flag | appId, flagName |
| POST | /feature-flags/v3/{appId}/flags/{flagName}/portals/batch/upsert | Batch set portal flag | appId, flagName |
| GET | /feature-flags/v3/{appId}/flags/{flagName}/portals/{portalId} | Get portal flag state | appId, flagName, portalId |
| PUT | /feature-flags/v3/{appId}/flags/{flagName}/portals/{portalId} | Set portal flag | appId, flagName, portalId |
| DELETE | /feature-flags/v3/{appId}/flags/{flagName}/portals/{portalId} | Delete portal flag | appId, flagName, portalId |

### Key Schemas
- **FlagResponse**: {appId, defaultState, flagName, overrideState}
- **FlagPutRequest**: {defaultState, overrideState}
- **PortalFlagStateResponse**: {appId, flagName, flagState, portalId}
- **PortalFlagStatePutRequest**: {flagState}

### Notes
- Feature flags control feature availability per-account
- Has `defaultState` and `overrideState` at app level, plus per-portal `flagState`
- "portals" in paths = HubSpot accounts

---

## App Uninstalls (Group: CRM)

**Base Path:** `/appinstalls/v3`
**Docs:** https://developers.hubspot.com/docs/guides/apps/authentication/working-with-oauth

### Endpoints (1 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| DELETE | /appinstalls/v3/external-install | Uninstall app | none |

### Notes
- Only 1 endpoint — remote uninstall capability
- Requires OAuth access token
