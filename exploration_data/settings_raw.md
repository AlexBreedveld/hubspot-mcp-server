## Business Units (Group: Business Units)

**Base Path:** 
**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /business-units/public/2026-03/business-units/user/{userId} | Retrieve brands by associated user | userId |

### Key Schemas
- ErrorDetail: { code, context, in, message, subCategory }
- PublicBusinessUnitLogoMetadata: { logoAltText, logoUrl, resizedUrl }
- CollectionResponsePublicBusinessUnitNoPaging: { results }
- Error: { category, context, correlationId, errors, links, message }
- PublicBusinessUnit: { id, logoMetadata, name }

### Security Schemes
- developer_hapikey: apiKey
- hapikey: apiKey
- oauth2: OAuth2 (authorizationCode)
- private_apps: apiKey
- private_apps_legacy: apiKey

### OAuth Scopes Used
- business-units-access

### Product Tier Requirements
- marketing: ENTERPRISE
- sales: FREE
- service: FREE
- cms: ENTERPRISE
- commerce: FREE
- crmHub: FREE
- dataHub: FREE

## Account Info (Group: Account)

**Base Path:** 
**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /account-info/2026-03/api-usage/daily/private-apps | Retrieve private app daily API usage | none |
| GET | /account-info/2026-03/details | Retrieve account details | none |

### Key Schemas
- ErrorDetail: { code, context, in, message, subCategory }
- ApiUsage: { collectedAt, currentUsage, fetchStatus, name, resetsAt, usageLimit }
- PortalInformationResponse: { accountType, additionalCurrencies, companyCurrency, dataHostingLocation, portalId, timeZone }
- Error: { category, context, correlationId, errors, links, message }
- CollectionResponseApiUsageNoPaging: { results }

### Security Schemes
- developer_hapikey: apiKey
- hapikey: apiKey
- oauth2: OAuth2 (authorizationCode)
- private_apps: apiKey
- private_apps_legacy: apiKey

### OAuth Scopes Used
- external-settings-access

### Product Tier Requirements
- marketing: FREE
- sales: FREE
- service: FREE
- cms: FREE
- commerce: FREE
- crmHub: FREE
- dataHub: FREE

## Audit Logs (Group: Account)

**Base Path:** 
**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /account-info/2026-03/activity/audit-logs | Retrieve audit logs | none |
| GET | /account-info/2026-03/activity/login | Retrieve login activity | none |
| GET | /account-info/2026-03/activity/security | Retrieve security history | none |

### Key Schemas
- CollectionResponsePublicLoginAuditForwardPaging: { paging, results }
- ErrorDetail: { code, context, in, message, subCategory }
- CollectionResponsePublicApiUserActionEventForwardPaging: { paging, results }
- ForwardPaging: { next }
- PublicLoginAudit: { countryCode, email, id, ipAddress, location, loginAt }
- ActingUser: { userEmail, userId }
- HydratedCriticalAction: { actingUser, countryCode, createdAt, id, infoUrl, ipAddress }
- PublicApiUserActionEvent: { actingUser, action, category, id, occurredAt, subCategory }
- Error: { category, context, correlationId, errors, links, message }
- CollectionResponseHydratedCriticalActionForwardPaging: { paging, results }
- NextPage: { after, link }

### Security Schemes
- developer_hapikey: apiKey
- hapikey: apiKey
- oauth2: OAuth2 (authorizationCode)
- private_apps: apiKey
- private_apps_legacy: apiKey

### OAuth Scopes Used
- critical-actions-access
- login-audit-access
- user-action-audits-read

### Product Tier Requirements
- marketing: FREE
- sales: FREE
- service: FREE
- cms: FREE
- commerce: FREE
- crmHub: FREE
- dataHub: FREE

## Multicurrency (Group: Settings)

**Base Path:** 
**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /settings/currencies/2026-03/central-fx-rates/add-currency | Add a new currency with central exchange rates. | none |
| GET | /settings/currencies/2026-03/central-fx-rates/information | Retrieve information about the central exchange rates feature. | none |
| GET | /settings/currencies/2026-03/central-fx-rates/unsupported-currencies | Retrieve currencies not supported by central exchange rates. | none |
| GET | /settings/currencies/2026-03/codes | Get all currency codes | none |
| GET | /settings/currencies/2026-03/company-currency | Get the company currency | none |
| PUT | /settings/currencies/2026-03/company-currency | Set or update the company currency. | none |
| GET | /settings/currencies/2026-03/exchange-rates | Get exchange rates | none |
| POST | /settings/currencies/2026-03/exchange-rates | Add a new exchange rate | none |
| POST | /settings/currencies/2026-03/exchange-rates/batch/create | Create multiple exchange rates | none |
| POST | /settings/currencies/2026-03/exchange-rates/batch/read | Retrieve multiple rates | none |
| POST | /settings/currencies/2026-03/exchange-rates/batch/update | Update multiple exchange rates | none |
| GET | /settings/currencies/2026-03/exchange-rates/current | Get all current exchange rates | none |
| POST | /settings/currencies/2026-03/exchange-rates/update-visibility | Change the visibility of a specific currency pairs | none |
| GET | /settings/currencies/2026-03/exchange-rates/{exchangeRateId} | Get the details for a specific exchange rate | exchangeRateId |
| PATCH | /settings/currencies/2026-03/exchange-rates/{exchangeRateId} | Update a conversion rate | exchangeRateId |

### Key Schemas
- CompanyCurrency: { createdAt, id }
- PublicObjectId: { id }
- CollectionResponseExchangeRateNoPaging: { results }
- StandardError: { category, context, errors, id, links, message }
- CompanyCurrencyUpdateRequest: { currencyCode }
- ExchangeRate: { conversionRate, createdAt, effectiveAt, fromCurrencyCode, id, toCurrencyCode }
- CollectionResponseCurrencyCodeInfoNoPaging: { results }
- CurrencyCodeInfo: { currencyCode, currencyName }
- CurrencyCreateRequest: { currencyCode }
- Error: { category, context, correlationId, errors, links, message }
- BatchResponseExchangeRateWithErrors: { completedAt, errors, links, numErrors, requestedAt, results }
- CurrencyPairUpdate: { fromCurrencyCode, toCurrencyCode, visibleInUI }
- ErrorDetail: { code, context, in, message, subCategory }
- ExchangeRateMultiplier: { conversionRate, effectiveAt }
- CollectionResponseExchangeRateForwardPaging: { paging, results }
- ForwardPaging: { next }
- BatchInputPublicObjectId: { inputs }
- BatchInputExchangeRateUpdateRequest: { inputs }
- CentralExchangeRatesInformation: { centralExchangeRatesEnabled }
- ExchangeRateUpdateRequest: { conversionRate, effectiveAt, id }
- BatchResponseExchangeRate: { completedAt, links, requestedAt, results, startedAt, status }
- ExchangeRateCreateRequest: { conversionRate, effectiveAt, fromCurrencyCode }
- BatchInputExchangeRateCreateRequest: { inputs }
- NextPage: { after, link }

### Security Schemes
- developer_hapikey: apiKey
- hapikey: apiKey
- oauth2: OAuth2 (authorizationCode)
- private_apps: apiKey
- private_apps_legacy: apiKey

### OAuth Scopes Used
- multi-currency-read
- multi-currency-write

### Product Tier Requirements
- marketing: FREE
- sales: FREE
- service: FREE
- cms: FREE
- commerce: FREE
- crmHub: FREE
- dataHub: FREE

## User Provisioning (Group: Settings)

**Base Path:** 
**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /settings/users/2026-03 |  | none |
| POST | /settings/users/2026-03 |  | none |
| GET | /settings/users/2026-03/roles | Retrieves the roles on an account | none |
| GET | /settings/users/2026-03/teams | See details about this account's teams | none |
| GET | /settings/users/2026-03/{userId} | Retrieves a user | userId |
| PUT | /settings/users/2026-03/{userId} | Modifies a user | userId |
| DELETE | /settings/users/2026-03/{userId} | Removes a user | userId |

### Key Schemas
- ErrorDetail: { code, context, in, message, subCategory }
- ForwardPaging: { next }
- PublicUser: { email, firstName, id, lastName, primaryTeamId, roleId }
- CollectionResponsePublicPermissionSetNoPaging: { results }
- PublicTeam: { id, name, secondaryUserIds, userIds }
- CollectionResponsePublicTeamNoPaging: { results }
- CollectionResponsePublicUserForwardPaging: { paging, results }
- UserProvisionRequest: { email, firstName, lastName, primaryTeamId, roleId, secondaryTeamIds }
- PublicUserUpdate: { firstName, lastName, primaryTeamId, roleId, secondaryTeamIds }
- Error: { category, context, correlationId, errors, links, message }
- NextPage: { after, link }
- PublicPermissionSet: { id, name, requiresBillingWrite }

### Security Schemes
- developer_hapikey: apiKey
- hapikey: apiKey
- oauth2: OAuth2 (authorizationCode)
- private_apps: apiKey
- private_apps_legacy: apiKey

### OAuth Scopes Used
- public-users-read
- public-users-write
- teams-read

### Product Tier Requirements
- marketing: FREE
- sales: FREE
- service: FREE
- cms: FREE
- commerce: FREE
- crmHub: FREE
- dataHub: FREE

## Tax Rates (Group: Settings)

**Base Path:** 
**Version:** 2026-03

### Endpoints
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /tax-rates/2026-03/tax-rates | Get all tax rates | none |
| GET | /tax-rates/2026-03/tax-rates/{taxRateGroupId} | Get a specific tax rate | taxRateGroupId |

### Key Schemas
- ErrorDetail: { code, context, in, message, subCategory }
- ForwardPaging: { next }
- CollectionResponsePublicTaxRateGroupForwardPaging: { paging, results }
- PublicTaxRateGroup: { active, createdAt, id, label, name, percentageRate }
- Error: { category, context, correlationId, errors, links, message }
- NextPage: { after, link }

### Security Schemes
- developer_hapikey: apiKey
- hapikey: apiKey
- oauth2: OAuth2 (authorizationCode)
- private_apps: apiKey
- private_apps_legacy: apiKey

### OAuth Scopes Used
- tax-rate-group-read

### Product Tier Requirements
- marketing: FREE
- sales: FREE
- service: FREE
- cms: FREE
- commerce: FREE
- crmHub: FREE
- dataHub: FREE
