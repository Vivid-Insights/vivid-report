---
title: "[TO WRITE: suggested in step 8, once the argument is settled]"
slug: "asylum-claim-assessment"
folder: "papers/0004-asylum-claim-assessment"
report-number: "0004"
authors:
  - name: "[TO WRITE: author]"
    affiliation: [1]
affiliations:
  1: Vivid Insights
date: 2026-10-09
version: "0.1"
keywords: []
references: references.yaml
---

## Abstract

Caseworkers deciding asylum claims read long case files, check country information and work to tight targets. Generative AI is now being tried on parts of that work. In 2024, the UK Home Office piloted two tools; one tool that summarises interview transcripts, Asylum Case Summarisation (ACS), and another that searches policy notes, Asylum Policy Search (APS), and reported time savings in small trials. This report asks whether generative AI can support a caseworker's reasoning without taking over the decision. The tool is also intended to reduce caseworkers' workload; this is an aim we have not yet tested. We built the Case Reflection Assistant (CRA), a chat tool that reviews a caseworker's initial assessment of a fictional case. The Case Reflection Assistant (CRA) checks that assessment against eleven topic areas drawn from the refugee definition, and asks one open question for each area the assessment leaves out. It is designed never to state an outcome. We describe what the tool does at each step and which steps it could simplify. We also set out the risks that come with this, including omitted information, misquoted law and checks dropped under pressure. Finally, we identify which decisions must stay with the caseworker, the risk that caseworkers come to rely on the tool, and propose an experiment, comparing assessments written with the Good CRA and with the Bad CRA on either side. No tests have yet been run, so the report shows what the tool could do and where it could fail, not how well it works.

*Step 8 revises it against the finished report. Keep this note below the working abstract until then.*

## What We Have Built

Case Reflection Assistant (CRA) is a chat tool used with fictional asylum cases. The caseworker chooses one of four cases and writes an initial assessment of whether the applicant may qualify for refugee status. The Case Reflection Assistant (CRA) then checks the assessment against eleven topic areas drawn from the Refugee definition in the 1951 Refugee Convention, from identity and nationality to country of origin information. It checks whether each area is addressed, not whether the reasoning is correct. For each topic area the assessment leaves out, the Case Reflection Assistant (CRA) asks one open question and explains why it is asking. The caseworker answers. When every area is covered or discussed, the tool lists them, and the caseworker writes a final assessment and submits it. Case Reflection Assistant is designed never to state, recommend or hint at an outcome: it questions the reasoning, and the caseworker decides.

## Introduction

*Step 6, written after the Methods and Results: a review of the area in four to six paragraphs, citing at least 20 papers, building from the general to the specific, with one paragraph of background for each of the three points, in order.*

## Methods

*Steps 3, 4 and 5, one point each — A, then B, then C — each written together with its Results: from the code and repository, thoroughly, with one sub-heading per point in the order of the Introduction, and every normative choice named.*

## Results

*Steps 3, 4 and 5: the examples and evidence for each point, under the same sub-headings as the Methods, written in the same step as the point's Methods.*

## Discussion

*Step 7, written straight after the Introduction: where the three points are answered. Ideally five paragraphs and no sub-headings: one per point in the order of the Methods, then the limitations, then looking ahead, linking back to the literature in the Introduction.*

## Data and code availability

*Step 11 states where the code, prompts and saved outputs behind the report can be found, and under what terms.*

## Disclaimer

This report was written with the help of agentic AI at every stage: gathering the material, describing the method, producing the figures, videos and interactive figures, checking the references and drafting the text. Each step was directed and reviewed by the authors, every quoted output comes from a saved file, and every number comes from code that can be re-run. Before publication the report was reviewed by the Vivid Insights team.

## References
