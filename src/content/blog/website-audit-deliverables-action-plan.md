---
title: "Website Audit Deliverables: What You Should Get, With Examples"
description: "What a website audit should deliver: a one-page summary, findings with evidence, an action plan with owners, and a list of what was not checked. With a sample report."
seoTitle: "Website Audit Deliverables, With Examples"
seoDescription: "The five things a website audit should deliver, with a complete example finding, a sample report and an Excel action plan you can use."
publishedAt: 2026-10-28
updatedAt: 2026-12-30
tags: ["Website Audit Automation", "Reporting", "Small Business Website", "Conversion"]
category: "Web Strategy"
draft: false
downloads:
  - file: "website-audit-deliverables-action-plan/website-action-plan.xlsx"
    label: "The action plan in Excel, which works out what to fix first"
  - file: "website-audit-deliverables-action-plan/sample-audit-report.pdf"
    label: "A sample audit report, two pages"
---

A website audit is worth paying for when somebody can start repairing things the same day. A score of 73 out of 100 does not do that. "The enquiry button on your three service pages opens a missing page" does.

So before you order an audit, or send one to a client, check that it contains these five things.

| Deliverable | The question it answers |
| --- | --- |
| One-page summary | What should we do first? |
| Findings with evidence | What is wrong, and how do you know? |
| Action plan | Who repairs it, and in which order? |
| Coverage list | What did you check, and what not? |
| Recheck | Is it really repaired? |

I made a sample report for an invented bakery and an Excel action plan you can fill in. Both are [at the end of this article](#downloads-title).

## 1. A summary that fits on one page

The owner of a small business will read one page. Put the most urgent problem in the first sentence, in words they use themselves:

> I checked 12 of 13 pages. One problem needs repair today: the enquiry button opens a missing page. Two more take less than an hour each. The new navigation can wait.

There is no score in it, and nothing is lost. The owner knows what to do, and knows that one page was not checked.

## 2. Findings that somebody else can reproduce

"Improve your conversion" is an opinion. A finding needs a page, some evidence and a repair. This is one complete finding from the sample report:

| Field | Example |
| --- | --- |
| Finding | The enquiry button opens a missing page |
| Where | All three service pages, phone and desktop |
| Evidence | The button points to `/contact-us/`, which answers 404. The page is now `/contact/` |
| Why it matters | Visitors who want to order cannot reach you this way |
| Repair | Point the button to `/contact/` and redirect the old address |
| Done when | Both addresses open the contact page on a phone and on a desktop |

The last row does the most work. Without it, "done" means that somebody changed something. With it, anybody can check.

Notice also what the finding does not say. It does not promise that the repair brings 20% more orders, because the audit cannot know that.

## 3. An action plan with an order and an owner

Thirty findings in a list are a burden. The same thirty findings in the right order are a plan.

A simple way to get there: score the effort and the effect from 1 to 5, then divide the effect by the effort. In the picture above, the broken button gets 5 and the new navigation gets 0.8, although the navigation has nearly the same effect. It is just five times more work.

Do the scoring together. The developer knows the effort, and the owner knows which page brings the customers. Then give each row **one** name. A task that belongs to "the team" belongs to nobody.

The number is there to start the conversation, not to end it. If the law requires a change, it goes to the top whatever the formula says.

## 4. An honest list of what was not checked

This is the part that is missing most easily, because it makes the report look weaker. It makes it more useful.

If the booking page runs on another company's system and you had no access, write that down. Otherwise the reader sees no problem listed for the booking page and believes it works.

The same goes for tools. A crawler can tell you that a contact form exists. Only a test message can tell you that somebody receives it.

## 5. A second look after the repairs

Agree on this before the work starts: does the audit end with the report, or does somebody check again? Open the same pages, use the "done when" sentence, and mark each finding as repaired or still open, with the date.

If you audit the same website every month, keep the number of each finding. Then you can tell an old problem that came back from a new one. How to do this automatically is in [my article on automated website reports](/blog/automated-website-audit-report-workflow/).

## Five questions to ask before you order an audit

1. Can I see one finding from an earlier report, with the client's name removed?
2. Which pages will you check, and which not?
3. Do you test the forms, or only look at them?
4. Who puts the findings in order, and do I have a say?
5. Do you check again after the repairs?

The first question tells you the most. If the example is a screenshot of a score, you know what you will get.

I build websites and the tools that check them, for example for [Websiteli](/projects/websiteli/). If you have an audit that nobody acts on, or need one that people will, <a href="/contact/#project-request" data-analytics-event="cta_click" data-analytics-cta-id="audit_sample_contact" data-analytics-location="article_sample">tell me about your website</a>.
