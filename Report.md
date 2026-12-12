---
title: "Creating specialised data science agents"
slug: "specialised-data-science-agents"
folder: "papers/0008-specialised-data-science-agents"
report-number: "0008"
authors:
  - name: "Florentine Mukamana"
    affiliation: [1, 2]
  - name: "David Sumpter"
    affiliation: [3]
  - name: "[CHECK: Mahi's full name]"
    affiliation: [4]
affiliations:
  1: University of Rwanda
  2: Rwanda Polytechnic – Tumba College
  3: Uppsala University
  4: "[CHECK: Mahi's affiliation]"
date: 2026-10-09
version: "0.1"
keywords: []
references: references.yaml
---

## Abstract

AI agents can now carry out a data analysis from a single request: they choose a method, write and run the code and report a result. A user who asked for the analysis cannot then see which choices were made, by whom, or on what grounds. We built the Agentic ML Advisor, an Obsidian workspace in which an AI agent (Claude Code) takes a user through a supervised machine-learning analysis in five steps, and the user takes the decisions the workspace's contract gives them, each put to them as numbered options. The agent's rules are written from chapters 2, 3, 4 and 13 of the textbook by @lindholm2026, and each rule is tagged as the book's advice or our own. The comparison of models and the choice between them are computed by code, and every choice is recorded with the tags of the rules it applied. We carried the workflow through six analyses of five public datasets. Of the 329 rules applied in them, 206 trace to the book and 95 are our own. While we did so, the method changed 9 times and the way the agent works with the user 28 times, and the largest group of those 28 changes, 13, concerned how the agent explains and asks. Given the same car data and one request, two general-purpose AI chats, Claude and Gemini, each compared several models, but neither set a success criterion or cited a source, and both used the test data more than once. The workspace report met all eleven criteria of a checklist written before the chat reports were read, four of them our own, and its test error on the same 78 cars lay between the errors of the chat models, as re-run or reconstructed. The scores were given by the agent that helped build the workspace, on one dataset, and the rules were revised on the same analyses that test them. The next steps are a blind second scorer, more datasets, and a single reviewed version of the code that computes the model choice.

*Step 8 revises it against the finished report. Keep this note below the working abstract until then.*

## What We Have Built

[TO WRITE: a short description of the Agentic ML Advisor for a reader who wants to see the workspace before the argument. It does not replace any part of the Methods.]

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
