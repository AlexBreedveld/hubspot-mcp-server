# Conversations — Conversations, Visitor Identification, Custom Channels

## Conversations (Group: Conversations)

**Base Path:** `/conversations/v3`
**Docs:** https://developers.hubspot.com/docs/guides/api/conversations/inbox-and-messages

### Endpoints (18 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| PUT | /conversations/conversations/v3/threads/{threadId}/assignee | Assign user to thread | threadId |
| DELETE | /conversations/conversations/v3/threads/{threadId}/assignee | Unassign user from thread | threadId |
| POST | /conversations/v3/conversations/actors/batch/read | Batch read actors | none |
| GET | /conversations/v3/conversations/actors/{actorId} | Get single actor | actorId |
| GET | /conversations/v3/conversations/channel-accounts | Get channel accounts | none |
| GET | /conversations/v3/conversations/channel-accounts/{channelAccountId} | Get channel account | channelAccountId |
| GET | /conversations/v3/conversations/channels | Get channels | none |
| GET | /conversations/v3/conversations/channels/{channelId} | Get channel | channelId |
| GET | /conversations/v3/conversations/inboxes | Get inboxes | none |
| GET | /conversations/v3/conversations/inboxes/{inboxId} | Get inbox | inboxId |
| GET | /conversations/v3/conversations/threads | Get threads | none |
| GET | /conversations/v3/conversations/threads/{threadId} | Get thread | threadId |
| DELETE | /conversations/v3/conversations/threads/{threadId} | Archive thread | threadId |
| PATCH | /conversations/v3/conversations/threads/{threadId} | Update thread | threadId |
| GET | /conversations/v3/conversations/threads/{threadId}/messages | Get message history | threadId |
| POST | /conversations/v3/conversations/threads/{threadId}/messages | Send message | threadId |
| GET | /conversations/v3/conversations/threads/{threadId}/messages/{messageId} | Get message | messageId, threadId |
| GET | /conversations/v3/conversations/threads/{threadId}/messages/{messageId}/original-content | Get original content | messageId, threadId |

### Key Schemas
- **PublicThread**: {id, status (OPEN/CLOSED), assignee, inbox info, channel info}
- **PublicMessage**: {text, richText, attachments, senders, recipients, direction, type}
- **AgentActor**, **BotActor**, **EmailActor**: Different actor types
- **ContactProfile**: {addresses, emails, name, org, phones}
- **CollectionResponsePublicThreadForwardPaging**: {paging, results}
- **CollectionResponsePublicMessageForwardPaging**: {paging, results}

### Notes
- Scope: `conversations.read` for GET, `conversations.write` for POST/PATCH/DELETE
- Actor ID Format: `A-{userId}` (Agent), `V-{contactId}` (Visitor), `E-{email}` (Email), `I-{appId}` (Integration), `S-hubspot` (System)
- Thread Statuses: OPEN or CLOSED; archived threads permanently deleted after 30 days
- Message Types: MESSAGE, COMMENT, WELCOME_MESSAGE
- Message Direction: INCOMING or OUTGOING
- Channel IDs: 1000=live chat, 1001=Facebook, 1002=email
- **WhatsApp**: Sending via API NOT supported
- Assignee: PUT to assign, DELETE to unassign — body format: `{"actorId": "email@example.com"}`
- Filter threads by: contactId, ticketId, inboxId
- Webhook events: conversation.creation, conversation.deletion, conversation.newMessage

---

## Visitor Identification (Group: Conversations)

**Base Path:** `/visitor-identification/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/conversations/visitor-identification

### Endpoints (1 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| POST | /visitor-identification/2026-03/tokens/create | Generate visitor token | none |

### Key Schemas
- **IdentificationTokenGenerationRequest**: {email, firstName, lastName}
- **IdentificationTokenResponse**: {token}

### Notes
- Purpose: Identify authenticated visitors to chat widget so they appear as known contacts
- Token expiry: 12 hours — cache but refresh at least every 12 hours
- Requires Professional or Enterprise subscription (403 error otherwise)
- Pass `identificationEmail` + `identificationToken` to `hsConversationsSettings` on frontend
- firstName/lastName optional (set on contact if new/name unknown)
- **Security**: For visitor identification only — NOT for authentication

---

## Custom Channels (Group: Conversations)

**Base Path:** `/conversations/custom-channels/2026-03`
**Docs:** https://developers.hubspot.com/docs/guides/api/conversations/create-custom-channels

### Endpoints (13 total)
| Method | Path | Summary | Required Params |
|--------|------|---------|-----------------|
| GET | /conversations/custom-channels/2026-03 | Get custom channels | none |
| POST | /conversations/custom-channels/2026-03 | Create custom channel | none |
| GET | /conversations/custom-channels/2026-03/{channelId} | Get channel | channelId |
| DELETE | /conversations/custom-channels/2026-03/{channelId} | Archive channel | channelId |
| PATCH | /conversations/custom-channels/2026-03/{channelId} | Update channel | channelId |
| PATCH | .../channel-account-staging-tokens/{accountToken} | Update staging token | accountToken, channelId |
| GET | /conversations/custom-channels/2026-03/{channelId}/channel-accounts | Get accounts | channelId |
| POST | /conversations/custom-channels/2026-03/{channelId}/channel-accounts | Create account | channelId |
| GET | .../channel-accounts/{channelAccountId} | Get account | channelAccountId, channelId |
| PATCH | .../channel-accounts/{channelAccountId} | Update account | channelAccountId, channelId |
| POST | /conversations/custom-channels/2026-03/{channelId}/messages | Publish message | channelId |
| GET | /conversations/custom-channels/2026-03/{channelId}/messages/{messageId} | Get message | channelId, messageId |
| PATCH | /conversations/custom-channels/2026-03/{channelId}/messages/{messageId} | Update message | channelId, messageId |

### Key Schemas
- **ChannelIntegrationMessageEgg**: {associateWithContactId, attachments, channelAccountId, inReplyToId, integrationIdempotencyId}
- **ChannelIntegrationParticipant**: {deliveryIdentifier, name, senderActorId}
- **FileAttachment**: {fileId, fileUsageType, type}
- **LocationAttachment**: {address, latitude, longitude, name, type}
- **ContactAttachment**: {contactProfile, type}
- **PreResolvedContact**: {contactPropertiesLeadingToMatch, contactVid}

### Notes
- Purpose: Create custom messaging channels that integrate with HubSpot's inbox
- Channel Account: specific instance of a channel
- Staging token mechanism for channel accounts
- `associateWithContactId` links messages to existing contacts
- Attachment types: file, location, header
