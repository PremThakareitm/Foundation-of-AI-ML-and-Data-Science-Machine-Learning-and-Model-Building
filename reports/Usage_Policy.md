# Usage Policy – Disaster Tweet Detection System
**Owner:** State Disaster Management Cell · **Status:** decision-support tool, human-in-the-loop

## Purpose
Surface *public* social-media posts that may report an active natural or accidental emergency (flood, fire, building collapse, landslide, cyclone, industrial accident) so trained verifiers can confirm and dispatch help faster.

## Permitted uses
- Ranking public posts for **human verification** of possible emergencies.
- Aggregate situational awareness: counts of alerts by district/time during a declared disaster.
- Locating people asking for rescue or help, **only to send help**.
- Post-event review of response times and model performance, using de-identified data.

## Prohibited uses
- Monitoring, profiling or tracking **protests, rallies, strikes, political or religious speech**, journalists, activists or any individual.
- Building watch-lists, identity databases, or sharing outputs with **police/intelligence for non-emergency purposes**.
- Automated action without a human: no auto-dispatch, no account reporting, no content takedown.
- Re-training or re-labelling the classifier on "unrest", "riot", "agitation" or similar political classes.
- Using private messages, closed groups, or scraped data that violates platform terms.
- Using model scores as evidence in any legal, disciplinary or immigration proceeding.

## Why the limits are needed (misuse risk)
Protest language overlaps heavily with disaster language ("fire", "chaos", "war zone", "attack", "police"). In our validation set, tweets like *"How dare you turn our streets into a war zone"* (Ferguson protest) are near the decision boundary. With a small label change, the same pipeline becomes a protest-surveillance tool – a chilling effect on free expression (Art. 19(1)(a), Constitution of India) and a privacy harm under the DPDP Act, 2023.

## Safeguards
1. **Purpose lock:** the label set is fixed to emergency classes; any change needs approval from an independent review board + legal.
2. **Data minimisation:** store tweet text, score and coarse location only; drop user handles after 30 days; no profile enrichment.
3. **Activation scope:** full monitoring only during a declared alert or disaster window; otherwise sampled keyword stream.
4. **Human verification** of 100% of alerts before any action. Threshold changes are logged with reason.
5. **Audit log & quarterly audit:** every query, export and threshold change is logged and reviewed; published transparency report (alerts, actions, false-positive rate).
6. **Access control:** role-based; no bulk export; no access for agencies outside disaster response.
7. **Sunset & redress:** policy reviewed yearly; public contact for complaints and data-deletion requests.
