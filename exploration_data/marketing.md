# Marketing & Communication Preferences API Exploration

## Single-send (Group: Marketing)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /marketing/email-campaigns/2026-03/single-send | Send an email | none |

### Key Schemas
- EmailSendStatusView: {completedAt, eventId, message, requestedAt, sendResult, startedAt, status, statusId}
- PublicSingleSendRequestEgg: {contactProperties, customProperties, emailId, message}
- PublicSingleSendEmail: {bcc, cc, from, replyTo, sendId, to}
- EventIdView: {created, id}
- Error: {category, context, correlationId, errors, links, message, subCategory}

### Notes from Documentation
- Requires scope: `transactional-email`
- Single-send API sends template emails created in HubSpot email editor via POST request
- emailId is the transactional email content ID from HubSpot email tool
- `message.to` is required; `from`, `cc`, `bcc`, `replyTo`, `sendId` are optional
- `contactProperties` sets contact property values on the contact record
- `customProperties` are template-specific key-value pairs referenced via `{{ custom.NAME }}` in HubL
- sendResult enum: SENT, QUEUED, PORTAL_SUSPENDED, INVALID_TO_ADDRESS, BLOCKED_DOMAIN, PREVIOUSLY_BOUNCED, PREVIOUS_SPAM, INVALID_FROM_ADDRESS, MISSING_CONTENT, MISSING_TEMPLATE_PROPERTIES
- CC'd contacts NOT tracked; email won't appear on their record timeline

---

## Campaigns Public Api (Group: Marketing)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /marketing/campaigns/2026-03 | Retrieve campaigns | none |
| POST | /marketing/campaigns/2026-03 | Create a campaign | none |
| POST | /marketing/campaigns/2026-03/batch/archive | Delete a batch of campaigns | none |
| POST | /marketing/campaigns/2026-03/batch/create | Create a batch of campaigns | none |
| POST | /marketing/campaigns/2026-03/batch/read | Read a batch of campaigns | none |
| POST | /marketing/campaigns/2026-03/batch/update | Update a batch of campaigns | none |
| GET | /marketing/campaigns/2026-03/{campaignGuid} | Read a campaign | campaignGuid |
| DELETE | /marketing/campaigns/2026-03/{campaignGuid} | Delete campaign | campaignGuid |
| PATCH | /marketing/campaigns/2026-03/{campaignGuid} | Update campaign | campaignGuid |
| GET | /marketing/campaigns/2026-03/{campaignGuid}/assets/{assetType} | List assets | assetType, campaignGuid |
| PUT | /marketing/campaigns/2026-03/{campaignGuid}/assets/{assetType}/{assetId} | Add asset association | assetId, assetType, campaignGuid |
| DELETE | /marketing/campaigns/2026-03/{campaignGuid}/assets/{assetType}/{assetId} | Remove asset association | assetId, assetType, campaignGuid |
| POST | /marketing/campaigns/2026-03/{campaignGuid}/budget | Add budget item | campaignGuid |
| GET | /marketing/campaigns/2026-03/{campaignGuid}/budget/totals | Read budget | campaignGuid |
| GET | /marketing/campaigns/2026-03/{campaignGuid}/budget/{budgetId} | Get budget item | budgetId, campaignGuid |
| PUT | /marketing/campaigns/2026-03/{campaignGuid}/budget/{budgetId} | Update budget item | budgetId, campaignGuid |
| DELETE | /marketing/campaigns/2026-03/{campaignGuid}/budget/{budgetId} | Delete budget item | budgetId, campaignGuid |
| GET | /marketing/campaigns/2026-03/{campaignGuid}/reports/contacts/{contactType} | Fetch contact IDs | campaignGuid, contactType |
| GET | /marketing/campaigns/2026-03/{campaignGuid}/reports/metrics | Get Campaign Metrics | campaignGuid |
| GET | /marketing/campaigns/2026-03/{campaignGuid}/reports/revenue | Fetch revenue | campaignGuid |
| POST | /marketing/campaigns/2026-03/{campaignGuid}/spend | Create campaign spend item | campaignGuid |
| GET | /marketing/campaigns/2026-03/{campaignGuid}/spend/{spendId} | Read campaign spend item | campaignGuid, spendId |
| PUT | /marketing/campaigns/2026-03/{campaignGuid}/spend/{spendId} | Update campaign spend item | campaignGuid, spendId |
| DELETE | /marketing/campaigns/2026-03/{campaignGuid}/spend/{spendId} | Delete campaign spend item | campaignGuid, spendId |

### Key Schemas
- PublicCampaignWithAssets: {assets, businessUnits, createdAt, id, properties, updatedAt}
- PublicCampaignInput: {properties}
- PublicSpendItem: {amount, createdAt, description, id, name, order, updatedAt}
- PublicBudgetTotals: {budgetItems, budgetTotal, currencyCode, remainingBudget, spendItems, spendTotal}
- CollectionResponseWithTotalPublicCampaign: {paging, results, total}

### Notes from Documentation
- Scopes: `marketing.campaigns.read` (all), `marketing.campaigns.write` (modify), `marketing.campaigns.revenue.read` (revenue)
- Campaign properties: hs_name, hs_start_date, hs_end_date, hs_notes, hs_audience, hs_currency_code, hs_campaign_status, hs_utm
- hs_campaign_status enum: planned, in_progress, active, paused, completed
- **hs_goal property was sunsetted July 9, 2025** - silently ignored, may cause parsing issues
- Campaign GUID is a UUID format; DELETE always returns 204 regardless of existence
- Asset types: AD_CAMPAIGN, BLOG_POST, CALL, CTA, WEB_INTERACTIVE, EMAIL, EXTERNAL_WEB_URL, FEEDBACK_SURVEY, FORM, LANDING_PAGE, MARKETING_EMAIL, MARKETING_EVENT, MEETING_EVENT, SOCIAL_BROADCAST, OBJECT_LIST, SITE_PAGE, AUTOMATION_PLATFORM_FLOW, etc.

---

## Transactional Single Send (Group: Marketing)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /marketing/transactional/2026-03/single-email/send | Send a single send transactional email asynchronously | none |
| GET | /marketing/transactional/2026-03/smtp-tokens | Query SMTP API tokens | none |
| POST | /marketing/transactional/2026-03/smtp-tokens | Create a SMTP API token | none |
| GET | /marketing/transactional/2026-03/smtp-tokens/{tokenId} | Query a single token by ID | tokenId |
| DELETE | /marketing/transactional/2026-03/smtp-tokens/{tokenId} | Delete a single token by ID | tokenId |
| POST | /marketing/transactional/2026-03/smtp-tokens/{tokenId}/password-reset | Reset the password of an existing token | tokenId |

### Key Schemas
- SmtpApiTokenRequestEgg: {campaignName, createContact}
- SmtpApiTokenView: {campaignName, createContact, createdAt, createdBy, emailCampaignId, id, password}
- PublicSingleSendRequestEgg: {contactProperties, customProperties, emailId, message}
- PublicSingleSendEmail: {bcc, cc, from, replyTo, sendId, to}
- EmailSendStatusView: {completedAt, eventId, message, requestedAt, sendResult, startedAt, status, statusId}

### Notes from Documentation
- Requires scope: `transactional-email`
- Three methods: In-app, SMTP API, Single-send API
- SMTP tokens created via API expire after 12 months; in-app tokens don't expire
- HubSpot auto-deactivates SMTP tokens found publicly on GitHub
- SMTP Host: smtp.hubapi.com (non-EU) or smtp-eu1.hubapi.com (EU); Ports: 25/587 (STARTTLS) or 465 (TLS)
- Password only returned on token creation; use password-reset to get new one

---

## Marketing Events (Group: Marketing)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /marketing/marketing-events/2026-03 | List events | none |
| POST | /marketing/marketing-events/2026-03/events | Create a marketing event | none |
| POST | /marketing/marketing-events/2026-03/events/upsert | Create or Update Multiple Marketing Events | none |
| POST | /marketing/marketing-events/2026-03/events/delete | Delete Multiple by External Ids | none |
| GET | /marketing/marketing-events/2026-03/events/search | Find App-Specific events | q |
| GET | /marketing/marketing-events/2026-03/events/{externalEventId} | Get by External IDs | externalEventId, externalAccountId |
| PUT | /marketing/marketing-events/2026-03/events/{externalEventId} | Create or update by external ID | externalEventId |
| DELETE | /marketing/marketing-events/2026-03/events/{externalEventId} | Delete by External IDs | externalEventId, externalAccountId |
| PATCH | /marketing/marketing-events/2026-03/events/{externalEventId} | Update by External IDs | externalEventId, externalAccountId |
| POST | /marketing/marketing-events/2026-03/events/{externalEventId}/cancel | Mark as cancelled | externalEventId, externalAccountId |
| POST | /marketing/marketing-events/2026-03/events/{externalEventId}/complete | Mark as completed | externalEventId, externalAccountId |
| POST | /marketing/marketing-events/2026-03/events/{externalEventId}/{subscriberState}/email-upsert | Record subscriber state by email | externalEventId, subscriberState, externalAccountId |
| POST | /marketing/marketing-events/2026-03/events/{externalEventId}/{subscriberState}/upsert | Record subscriber state by contact ID | externalEventId, subscriberState, externalAccountId |
| POST | /marketing/marketing-events/2026-03/batch/archive | Delete Multiple by ObjectId | none |
| POST | /marketing/marketing-events/2026-03/batch/update | Update Multiple by ObjectId | none |
| POST | /marketing/marketing-events/2026-03/attendance/{externalEventId}/{subscriberState}/create | Record Participants by ContactId with External Ids | externalEventId, subscriberState |
| POST | /marketing/marketing-events/2026-03/attendance/{externalEventId}/{subscriberState}/email-create | Record Participants by Email with External Ids | externalEventId, subscriberState |
| GET | /marketing/marketing-events/2026-03/associations/{externalAccountId}/{externalEventId}/lists | Get associated lists (external IDs) | externalAccountId, externalEventId |
| PUT | /marketing/marketing-events/2026-03/associations/{externalAccountId}/{externalEventId}/lists/{listId} | Associate list (external IDs) | externalAccountId, externalEventId, listId |
| DELETE | /marketing/marketing-events/2026-03/associations/{externalAccountId}/{externalEventId}/lists/{listId} | Disassociate list (external IDs) | externalAccountId, externalEventId, listId |
| GET | /marketing/marketing-events/2026-03/associations/{marketingEventId}/lists | Get associated lists (internal ID) | marketingEventId |
| PUT | /marketing/marketing-events/2026-03/associations/{marketingEventId}/lists/{listId} | Associate list (internal ID) | marketingEventId, listId |
| DELETE | /marketing/marketing-events/2026-03/associations/{marketingEventId}/lists/{listId} | Disassociate list (internal ID) | marketingEventId, listId |
| GET | /marketing/marketing-events/2026-03/participations/contacts/{contactIdentifier}/breakdown | Read participation breakdown by contact | contactIdentifier |
| GET | /marketing/marketing-events/2026-03/participations/{externalAccountId}/{externalEventId} | Read participation counters (external) | externalAccountId, externalEventId |
| GET | /marketing/marketing-events/2026-03/participations/{externalAccountId}/{externalEventId}/breakdown | Read participation breakdown (external) | externalAccountId, externalEventId |
| GET | /marketing/marketing-events/2026-03/participations/{marketingEventId} | Read participation counters (internal) | marketingEventId |
| GET | /marketing/marketing-events/2026-03/participations/{marketingEventId}/breakdown | Read participation breakdown (internal) | marketingEventId |
| GET | /marketing/marketing-events/2026-03/{appId}/settings | Retrieve app settings | appId |
| POST | /marketing/marketing-events/2026-03/{appId}/settings | Update app settings | appId |
| GET | /marketing/marketing-events/2026-03/{externalEventId}/identifiers | Find by External Event Id | externalEventId |
| GET | /marketing/marketing-events/2026-03/{objectId} | Get by objectId | objectId |
| DELETE | /marketing/marketing-events/2026-03/{objectId} | Delete by objectId | objectId |
| PATCH | /marketing/marketing-events/2026-03/{objectId} | Update by objectId | objectId |
| POST | /marketing/marketing-events/2026-03/{objectId}/attendance/{subscriberState}/create | Record Participants by ContactId with Object Id | objectId, subscriberState |
| POST | /marketing/marketing-events/2026-03/{objectId}/attendance/{subscriberState}/email-create | Record Participants by Email with Object Id | objectId, subscriberState |

### Key Schemas
- MarketingEventPublicReadResponse: {attendees, cancellations, createdAt, customProperties, endDateTime, eventCancelled, eventCompleted, eventDescription, ...}
- MarketingEventPublicUpdateRequestV2: {customProperties, endDateTime, eventCancelled, eventDescription, eventName, eventOrganizer, eventType, eventUrl}
- MarketingEventEmailSubscriber: {contactProperties, email, interactionDateTime, properties}
- ParticipationProperties: {attendanceDurationSeconds, attendancePercentage, attendanceState, occurredAt}
- MarketingEventIdentifiersResponse: {appInfo, externalAccountId, externalEventId, marketingEventName, objectId}

### Notes from Documentation
- Scopes: `crm.objects.marketing_events.read` and/or `crm.objects.marketing_events.write`
- **Dual ID system**: objectId (internal, any app) vs externalEventId+externalAccountId (app-specific only)
- subscriberState values: REGISTERED, ATTENDED, CANCELLED
- Event properties: eventName, eventType, eventOrganizer, eventDescription, eventUrl, eventCancelled, startDateTime, endDateTime
- App settings require eventDetailsURL with %s placeholder for externalEventId
- HubSpot sends X-HubSpot-Signature-v3 for callback verification

---

## Marketing Emails (Group: Marketing)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /marketing/emails/2026-03 | List emails | none |
| POST | /marketing/emails/2026-03 | Create email | none |
| POST | /marketing/emails/2026-03/ab-test/create-variation | Create A/B test variation | none |
| POST | /marketing/emails/2026-03/clone | Clone a marketing email | none |
| GET | /marketing/emails/2026-03/statistics/histogram | Get aggregated statistic intervals | none |
| GET | /marketing/emails/2026-03/statistics/list | Get aggregated statistics | none |
| GET | /marketing/emails/2026-03/{emailId} | Get email details | emailId |
| DELETE | /marketing/emails/2026-03/{emailId} | Delete a marketing email | emailId |
| PATCH | /marketing/emails/2026-03/{emailId} | Update a marketing email | emailId |
| GET | /marketing/emails/2026-03/{emailId}/ab-test/get-variation | Get A/B test variation | emailId |
| GET | /marketing/emails/2026-03/{emailId}/draft | Get draft version | emailId |
| PATCH | /marketing/emails/2026-03/{emailId}/draft | Create or update draft | emailId |
| POST | /marketing/emails/2026-03/{emailId}/draft/reset | Reset the draft version | emailId |
| POST | /marketing/emails/2026-03/{emailId}/publish | Publish or send a marketing email | emailId |
| GET | /marketing/emails/2026-03/{emailId}/revisions | Get revisions | emailId |
| GET | /marketing/emails/2026-03/{emailId}/revisions/{revisionId} | Get a revision | emailId, revisionId |
| POST | /marketing/emails/2026-03/{emailId}/revisions/{revisionId}/restore | Restore a revision | emailId, revisionId |
| POST | /marketing/emails/2026-03/{emailId}/revisions/{revisionId}/restore-to-draft | Restore a revision to DRAFT | emailId, revisionId |
| POST | /marketing/emails/2026-03/{emailId}/unpublish | Unpublish or cancel an email | emailId |

### Key Schemas
- PublicEmail: {activeDomain, allEmailCampaignIds, archived, businessUnitId, campaign, campaignName, campaignUtm, clonedFrom, ...}
- EmailCreateRequest: {activeDomain, archived, businessUnitId, campaign, content, feedbackSurveyId, folderIdV2, from, ...}
- EmailUpdateRequest: {activeDomain, archived, businessUnitId, campaign, content, folderIdV2, from, jitterSendTime, ...}
- AbTestCreateRequestVNext: {contentId, variationName}
- EmailCloneRequestVNext: {cloneName, id, language}
- PublicEmailToDetails: {contactIds, contactIlsLists, contactLists, limitSendFrequency, suppressGraymail}
- EmailStatisticInterval: {aggregations, interval}

### Notes from Documentation
- `/publish` and `/unpublish` endpoints require Marketing Hub Enterprise or transactional email add-on
- **folderId field deprecated since Jan 28, 2025** - use `folderIdV2` instead
- businessUnitId field used for Brands add-on (business units = brands)
- Marketing Email API cannot be used for sales emails (use Engagements API)
- Revision system with restore-to-draft capability
- A/B testing via create-variation and get-variation endpoints
- Statistics via /statistics/histogram and /statistics/list

---

## Forms (Group: Marketing)

**Base Path:** https://api.hubapi.com

**Version:** 2026-09-beta

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /marketing/forms/2026-09-beta | Retrieve forms | none |
| POST | /marketing/forms/2026-09-beta | Create form | none |
| GET | /marketing/forms/2026-09-beta/{formId} | Retrieve form | formId |
| PUT | /marketing/forms/2026-09-beta/{formId} | Update form | formId |
| DELETE | /marketing/forms/2026-09-beta/{formId} | Delete form | formId |
| PATCH | /marketing/forms/2026-09-beta/{formId} | Partially update form | formId |

### Key Schemas
- FormDefinitionBase: {} (base class)
- HubSpotFormDefinition: {} (extends FormDefinitionBase)
- HubSpotFormDefinitionCreateRequest: {} (for creating)
- HubSpotFormConfiguration: {allowLinkToResetKnownValues, archivable, cloneable, createNewContactForNewEmail, editable, embedType, language, lifecycleStages}
- FormDisplayOptions: {cssClass, renderRawHtml, style, submitButtonText, theme}
- FormStyle: {backgroundWidth, fontFamily, helpTextColor, helpTextSize, labelTextColor, labelTextSize, legalConsentTextColor, legalConsentTextSize}
- LegalConsentOptionsImplicitConsentToProcess: {communicationConsentText, communicationsCheckboxes, consentToProcessText, privacyText, type}
- LegalConsentOptionsExplicitConsentToProcess: {communicationConsentText, communicationsCheckboxes, consentToProcessCheckboxLabel, consentToProcessFooterText, consentToProcessText, privacyText, type}
- Various field types: MultiLineTextField, MobilePhoneField, DatepickerField, DropdownField, RadioField, EmailField, PhoneField

### Notes from Documentation
- Required scope: `forms`
- Form types: `hubspot` (default, editable), `captured` (external HTML), `flow` (pop-up), `blog_comment` (auto-created)
- **Note: Spec version is 2026-09-beta** - may have API changes
- Forms API is for managing form definitions, NOT for submitting data (separate Submit endpoint exists)
- HubSpotFormDefinition schemas appear empty in spec; actual structure is in field type schemas
- Legal consent types: None, ImplicitConsentToProcess, ExplicitConsentToProcess
- Only 6 CRUD endpoints (simplest Marketing API category)

---

## Subscriptions (Group: Communication Preferences)

**Base Path:** https://api.hubapi.com

**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /communication-preferences/2026-03/definitions | Retrieve all subscription definitions | none |
| POST | /communication-preferences/2026-03/links/generate | Generate subscription links | channel |
| POST | /communication-preferences/2026-03/statuses/batch/read | Batch retrieve subscription statuses | channel |
| POST | /communication-preferences/2026-03/statuses/batch/unsubscribe-all | Batch unsubscribe from all subscriptions | channel |
| POST | /communication-preferences/2026-03/statuses/batch/unsubscribe-all/read | Batch retrieve opted-out contacts | channel |
| POST | /communication-preferences/2026-03/statuses/batch/write | Batch update subscription status | none |
| GET | /communication-preferences/2026-03/statuses/{subscriberIdString} | Get subscription preferences | subscriberIdString, channel |
| POST | /communication-preferences/2026-03/statuses/{subscriberIdString} | Update subscription status | subscriberIdString |
| GET | /communication-preferences/2026-03/statuses/{subscriberIdString}/unsubscribe-all | Get unsubscribed status | subscriberIdString, channel |
| POST | /communication-preferences/2026-03/statuses/{subscriberIdString}/unsubscribe-all | Unsubscribe from all | subscriberIdString, channel |

### Key Schemas
- PublicStatus: {businessUnitId, channel, legalBasis, legalBasisExplanation, setStatusSuccessReason, source, status, subscriberIdString}
- PublicWideStatus: {businessUnitId, channel, status, subscriberIdString, timestamp, wideStatusType}
- PublicStatusRequest: {channel, legalBasis, legalBasisExplanation, statusState, subscriberIdString, subscriptionId}
- PartialPublicStatusRequest: {channel, legalBasis, legalBasisExplanation, statusState, subscriptionId}
- PublicStatusBulkResponse: {statuses, subscriberIdString}
- LinkGenerationResponse: {managePreferencesUrl, subscriberIdString, unsubscribeAllUrl, unsubscribeSingleUrl}
- PublicSubscriptionTranslation: {createdAt, description, languageCode, name, subscriptionId, updatedAt}

### Notes from Documentation
- Scopes: `communication_preferences.read`, `communication_preferences.write`, `communication_preferences.read_write`
- **Batch endpoints require Marketing Hub Enterprise**: `communication_preferences.statuses.batch.read/write`
- Status values: SUBSCRIBED, UNSUBSCRIBED, NOT_SPECIFIED
- Wide status types: PORTAL_WIDE, BUSINESS_UNIT_WIDE (with Brands add-on)
- businessUnitId 0 = default Account brand
- Legal basis values: CONSENT_WITH_NOTICE, LEGITIMATE_INTEREST_PQL, LEGITIMATE_INTEREST_OTHER
- `channel` currently only supports `EMAIL`
- subscriberIdString is typically an email address
- `/links/generate` creates preference management URLs
