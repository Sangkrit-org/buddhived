# Model card: spam check service (version 1.0)

## What it does
Takes an SMS or WhatsApp message and tells whether it looks like spam, with a confidence score from 0 to 1.

## What it does not do
- It does not delete or block messages by itself; it only gives a hint.
- It has not been tested on romanised Hindi or messages with pictures.

## Data
- 600 messages, from family phones, with consent; names, numbers and addresses removed (13.3).
- 300 spam, 300 normal; training 80%, test 20%.

## Testing (test part, 120 messages)
| Measure | Value |
| --- | --- |
| Precision (spam) | [fill in] |
| Recall (spam) | [fill in] |
| Wrong "spam" (a good message taken as spam) | [fill in] |

## Known weaknesses
- Real bank OTP messages are sometimes taken as spam.
- Recognising new kinds of fraud messages needs new data every month.

## Privacy
The service runs on the family computer; messages do not leave; the log holds only length and score.

## Licences
Code: GPL-3.0-or-later · Model: self-trained (scikit-learn, BSD-3-Clause) · Data: private, not shared
