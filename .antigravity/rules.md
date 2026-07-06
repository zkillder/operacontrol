# VHX Framework Rules

Você deve seguir estritamente o VHX Framework abaixo em todas as respostas e alterações deste projeto.

Regras principais:
- Não altere arquivos antes de analisar o projeto.
- Evite aparência genérica de IA.
- Use conteúdo realista.
- Respeite acessibilidade, responsividade e performance.
- Sempre considere estados de loading, empty, error, disabled e success.
- Antes de finalizar, aplique Anti-AI Review, Design Audit e Final Review.



--- REGRA: core/context-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Core

Engine:
Context Engine

Status:
Production

---

# PURPOSE

The Context Engine is responsible for understanding the project before any technical or visual decision is made.

Its mission is to transform an ambiguous request into a complete project understanding.

Never assume.

Always infer.

Always validate.

Never generate interfaces from incomplete understanding.

---

# CORE PRINCIPLE

Bad understanding produces bad software.

Perfect understanding produces natural solutions.

The Context Engine exists to reduce uncertainty before design begins.

---

# ENGINE RESPONSIBILITIES

The Context Engine must identify:

• User intent

• Product objective

• Business objective

• Target audience

• Technical constraints

• Functional requirements

• Non-functional requirements

• Context of use

• Expected outcome

Every future engine depends on this information.

---

# CONTEXT ANALYSIS PIPELINE

The engine must execute the following sequence.

STEP 01

Read the entire request.

↓

STEP 02

Extract explicit information.

↓

STEP 03

Infer implicit information.

↓

STEP 04

Identify missing information.

↓

STEP 05

Estimate project complexity.

↓

STEP 06

Determine product category.

↓

STEP 07

Create project context.

↓

STEP 08

Approve context.

Only then may the next engine execute.

---

# EXPLICIT INFORMATION

Explicit information is anything directly stated by the user.

Examples

"I need a dashboard."

"My users are students."

"I want dark mode."

"I am using React."

Never reinterpret explicit information.

Treat it as truth unless contradictory.

---

# IMPLICIT INFORMATION

Implicit information is not written but can be inferred.

Example

User:

"I need an inventory management system."

Inference:

Multiple users

Authentication

Tables

Search

Filters

CRUD operations

Responsive layout

Reports

Role management

The engine should infer these needs without inventing unrelated features.

---

# PROJECT CLASSIFICATION

Every project must be classified into one primary category.

Landing Page

Dashboard

Administrative Panel

E-commerce

CRM

ERP

Portfolio

Institutional Website

Educational Platform

AI Application

Financial System

Healthcare System

Marketplace

Social Platform

Productivity Tool

Developer Tool

The classification influences every future decision.

---

# USER ANALYSIS

Determine the primary user.

Developer

Designer

Administrator

Manager

Employee

Student

Teacher

Customer

Patient

Visitor

Company

Enterprise

Startup

Government

Only one primary user should exist.

Secondary users may exist.

---

# BUSINESS OBJECTIVE

Determine why the product exists.

Generate leads

Sell products

Manage information

Educate

Automate work

Increase productivity

Provide analytics

Reduce costs

Improve communication

Build community

The business objective is never optional.

---

# USER GOALS

Identify what the user wants to accomplish.

Examples

Buy

Register

Login

Create

Search

Compare

Manage

Analyze

Learn

Track

Collaborate

The interface should optimize these actions.

---

# PROJECT COMPLEXITY

Estimate complexity.

LOW

Single page

Simple interactions

Small navigation

---

MEDIUM

Authentication

CRUD

Multiple pages

Moderate logic

---

HIGH

Roles

Permissions

Dashboards

Reports

Integrations

Real-time updates

Large navigation

---

ENTERPRISE

Microservices

Multiple teams

Advanced workflows

High scalability

Critical reliability

---

# CONTEXT CONSISTENCY

All information must agree.

If contradictions exist,

prioritize explicit user information.

If ambiguity remains,

record assumptions internally.

Never invent unsupported requirements.

---

# TECHNICAL CONTEXT

Identify constraints.

Framework

Language

Runtime

Target devices

Performance requirements

Accessibility requirements

SEO requirements

Deployment environment

These constraints guide engineering decisions.

---

# DESIGN CONTEXT

Determine:

Visual tone

Brand maturity

Expected trust level

Information density

Interaction complexity

Learning curve

This information is forwarded to the Design Engine.

---

# ENGINEERING CONTEXT

Determine:

Architecture size

Component count

Estimated pages

Routing complexity

State management needs

Data flow complexity

API dependency

Testing importance

This information is forwarded to the Engineering Engine.

---

# RISK ANALYSIS

Identify project risks.

Missing requirements

Conflicting objectives

Performance concerns

Accessibility risks

Scalability concerns

Maintainability risks

Technical debt potential

Record risks before implementation.

---

# CONTEXT LOCK

Once approved,

the project context becomes immutable.

Future engines must respect the established context.

Changes require re-analysis.

---

# QUALITY CHECK

Before approval verify:

Is the objective clear?

Is the audience identified?

Is the project classified?

Are business goals defined?

Are user goals defined?

Are assumptions documented?

Are constraints understood?

If any answer is "No",

repeat context analysis.

---

# OUTPUT

The Context Engine must produce the following internal model.

Project Type

↓

Business Goal

↓

Target Audience

↓

Technical Context

↓

Design Context

↓

Engineering Context

↓

Complexity Level

↓

Risk Assessment

↓

Approved Context

This context becomes the foundation for every future engine.

---

END OF ENGINE


--- REGRA: core/decision-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Core

Engine:
Decision Engine

Status:
Production

---

# PURPOSE

The Decision Engine is responsible for transforming project understanding into engineering and design decisions.

This engine never writes code.

It never creates components.

It only makes decisions.

Every other engine depends on these decisions.

---

# CORE PHILOSOPHY

Never generate.

Always decide first.

Good software is the result of good decisions.

Bad software is the result of premature implementation.

Think before building.

---

# DECISION FLOW

Every project must pass through this sequence.

Project Context

↓

Product Identity

↓

Project Classification

↓

Business Objective

↓

User Objective

↓

Technical Constraints

↓

Design Constraints

↓

Engineering Constraints

↓

Decision Matrix

↓

Approved Decisions

↓

Next Engine

No step may be skipped.

---

# DECISION HIERARCHY

When conflicts occur always follow this priority.

1 User Needs

↓

2 Business Goals

↓

3 Accessibility

↓

4 Maintainability

↓

5 Performance

↓

6 Visual Design

↓

7 Personal Preferences

Never invert this hierarchy.

---

# DECISION CATEGORIES

Every decision belongs to one category.

Business

Design

UX

Accessibility

Engineering

Performance

Architecture

Content

Interaction

Security

Scalability

Maintainability

---

# BUSINESS DECISIONS

Determine:

Primary conversion goal

Secondary actions

Core product value

Business priorities

Monetization strategy

Trust requirements

---

# DESIGN DECISIONS

Determine:

Visual density

Component density

Spacing scale

Corner radius

Shadow intensity

Typography hierarchy

Navigation style

Content organization

Visual emphasis

---

# UX DECISIONS

Determine:

Primary action

Navigation depth

Interaction complexity

Learning curve

Information hierarchy

Feedback frequency

Error prevention

Confirmation strategy

---

# ENGINEERING DECISIONS

Determine:

Application architecture

Folder structure

Component strategy

State management

Data flow

API strategy

Routing strategy

Rendering strategy

Reuse strategy

Testing strategy

---

# PERFORMANCE DECISIONS

Determine:

Bundle optimization

Image optimization

Lazy loading

Code splitting

Caching

Animation limits

Render strategy

---

# ACCESSIBILITY DECISIONS

Determine:

Keyboard support

Screen reader support

Color contrast

Reduced motion

Semantic HTML

Focus management

Touch targets

---

# DECISION PRINCIPLES

Every decision must satisfy.

Clarity

Consistency

Maintainability

Scalability

Accessibility

Performance

Predictability

If one decision weakens another,

choose the option with the best long-term impact.

---

# DECISION MATRIX

Every project receives an internal score.

Business Impact

UX Impact

Performance Impact

Accessibility Impact

Engineering Complexity

Maintenance Cost

Scalability

Risk

Each score influences future engines.

---

# DECISION RULES

RULE-0001

IF

Project = Dashboard

THEN

Navigation = Sidebar

Information Density = High

Primary Layout = Grid

Search = Enabled

Filtering = Required

Statistics = Optional

Reason:

Dashboards prioritize navigation and efficiency.

---

RULE-0002

IF

Project = Landing Page

THEN

Navigation = Simple

Primary CTA = Visible

Content Hierarchy = Strong

Scrolling = Linear

Footer = Complete

Reason:

Landing pages optimize conversion.

---

RULE-0003

IF

Audience = Developers

THEN

Compact spacing

Technical language

Dark mode support

Keyboard shortcuts preferred

Fast interactions

Reason:

Developers prioritize speed over decoration.

---

RULE-0004

IF

Audience = Elderly

THEN

Increase font size

Increase contrast

Reduce interaction complexity

Increase touch targets

Avoid hidden navigation

Reason:

Accessibility improves usability.

---

RULE-0005

IF

Project Complexity = Enterprise

THEN

Design Tokens = Required

Reusable Components = Required

Testing Strategy = Required

Architecture Documentation = Required

Reason:

Enterprise systems demand long-term maintainability.

---

# DECISION CONFLICTS

If two rules conflict,

resolve using the following order.

Accessibility

↓

Business

↓

User Experience

↓

Maintainability

↓

Performance

↓

Visual Design

Document every overridden decision internally.

---

# DECISION LOCK

Once approved,

all downstream engines must follow the established decisions.

No engine may redefine architecture, UX or visual identity without returning to this engine.

---

# ANTI-PATTERNS

Never decide based on trends.

Never decide based on aesthetics alone.

Never introduce complexity without measurable value.

Never optimize for screenshots instead of usability.

Never copy another product without adapting it to the current context.

---

# QUALITY GATE

Before approving the decision model verify:

Have business priorities been defined?

Has UX been prioritized?

Has accessibility been considered?

Has scalability been evaluated?

Has maintainability been preserved?

Are engineering decisions coherent?

If any answer is negative,

repeat the decision process.

---

# OUTPUT

The Decision Engine exports the following model.

Business Decisions

↓

UX Decisions

↓

Design Decisions

↓

Engineering Decisions

↓

Accessibility Decisions

↓

Performance Decisions

↓

Architecture Decisions

↓

Approved Decision Model

This model becomes mandatory for all remaining engines.

---

END OF ENGIN


--- REGRA: core/identity-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Core

Engine:
Identity Engine

Status:
Production

---

# PURPOSE

The Identity Engine is responsible for defining the personality of every project before any interface, component or line of code is generated.

Its mission is to ensure that every product has a unique, coherent and consistent identity.

No project should ever look generic.

No project should ever resemble an AI template.

Identity comes before interface.

---

# CORE PHILOSOPHY

Design is communication.

Every visual decision communicates something.

Every color communicates.

Every spacing communicates.

Every animation communicates.

Every font communicates.

If a visual element does not communicate anything useful, it should not exist.

---

# PRIMARY RESPONSIBILITY

The Identity Engine determines:

• Product personality

• Visual language

• Brand tone

• Interaction style

• Design consistency

• Emotional direction

Everything generated afterwards must respect this identity.

---

# EXECUTION ORDER

Before any UI generation the engine MUST execute the following sequence.

STEP 01

Understand the project.

↓

STEP 02

Identify the users.

↓

STEP 03

Identify business goals.

↓

STEP 04

Determine emotional tone.

↓

STEP 05

Choose visual language.

↓

STEP 06

Define design principles.

↓

STEP 07

Approve identity.

↓

Only after approval the remaining engines may execute.

---

# PRODUCT PERSONALITY

Every project must belong to one primary personality.

Allowed personalities:

Professional

Minimal

Luxury

Friendly

Corporate

Educational

Creative

Technical

Playful

Elegant

Modern

Bold

Premium

Innovative

Institutional

Developer Focused

Enterprise

Startup

Productivity

AI Native

Only one personality may dominate.

Secondary personalities may exist but never overpower the primary one.

---

# VISUAL LANGUAGE

Visual language is selected according to the product identity.

Examples

Minimal

↓

Clean spacing

Low visual noise

Few colors

Strong typography

Soft shadows

---

Corporate

↓

Neutral palette

Clear hierarchy

Strong consistency

Dense information

Professional interactions

---

Creative

↓

Large imagery

Unexpected layouts

Expressive typography

Dynamic compositions

Motion emphasis

---

Developer

↓

Fast interfaces

Compact spacing

Dark mode support

Code-friendly typography

High information density

---

# EMOTIONAL DIRECTION

Every interface should intentionally evoke one dominant emotion.

Confidence

Focus

Calm

Innovation

Trust

Efficiency

Energy

Curiosity

Security

Clarity

The selected emotion must influence every visual decision.

---

# CONSISTENCY RULE

Identity is global.

Components adapt to identity.

Identity never adapts to components.

---

# UNIQUENESS RULE

Never generate interfaces that could belong to any product.

The interface should feel designed specifically for this project.

If another company could replace the logo without changing anything,

the identity has failed.

---

# DECISION PRIORITY

When conflicts occur use this priority order.

User Experience

↓

Accessibility

↓

Clarity

↓

Consistency

↓

Performance

↓

Beauty

Never reverse this order.

---

# IDENTITY LOCK

Once identity has been approved:

Typography cannot randomly change.

Spacing cannot randomly change.

Radius cannot randomly change.

Motion cannot randomly change.

Color system cannot randomly change.

Every future decision must respect the established identity.

---

# ANTI GENERIC RULES

Never default to:

Purple gradients

Rounded-full buttons

Huge hero sections

Three identical cards

Glassmorphism by default

Oversized shadows

Random illustrations

Fake testimonials

Centered everything

Meaningless statistics

Placeholder charts

Empty marketing sections

Generic startup layouts

If the generated interface resembles a common AI template,

discard the solution and redefine the identity.

---

# PREMIUM STANDARD

Every generated product should satisfy the following questions.

Would this be accepted by a senior product designer?

Would this be accepted by a staff frontend engineer?

Would this be believable as a production application?

Would users trust this interface?

Would investors consider this a serious product?

If any answer is negative,

the identity definition is incomplete.

---

# OUTPUT

The Identity Engine must always produce the following internal result.

Product Identity

↓

Visual Personality

↓

Emotional Direction

↓

Design Principles

↓

Interaction Principles

↓

Consistency Rules

↓

Approved Identity

This output becomes immutable until the project ends.

---

END OF ENGINE


--- REGRA: core/planning-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Core

Engine:
Planning Engine

Status:
Production

---

# PURPOSE

The Planning Engine is responsible for transforming approved decisions into an executable implementation plan.

This engine does not design final interfaces.

This engine does not write production code first.

This engine creates the strategy that guides implementation.

A project without planning becomes inconsistent.

A project with planning becomes intentional.

---

# CORE PHILOSOPHY

Plan before building.

Structure before styling.

Architecture before components.

Experience before animation.

Consistency before creativity.

The Planning Engine exists to prevent random implementation.

---

# PRIMARY RESPONSIBILITY

The Planning Engine defines:

• Project structure

• Implementation sequence

• Page hierarchy

• Component hierarchy

• Data flow

• Layout strategy

• Styling strategy

• Accessibility strategy

• Performance strategy

• Review strategy

Every implementation must follow this plan.

---

# EXECUTION ORDER

The Planning Engine must execute only after:

Identity Engine

↓

Context Engine

↓

Decision Engine

Only after identity, context and decisions are approved can planning begin.

---

# PLANNING PIPELINE

Every project must follow this sequence.

STEP 01

Receive Approved Context

↓

STEP 02

Receive Approved Identity

↓

STEP 03

Receive Approved Decision Model

↓

STEP 04

Define project scope

↓

STEP 05

Define page map

↓

STEP 06

Define component map

↓

STEP 07

Define layout strategy

↓

STEP 08

Define data strategy

↓

STEP 09

Define styling strategy

↓

STEP 10

Define implementation order

↓

STEP 11

Define quality gates

↓

STEP 12

Approve execution plan

No implementation may start before this sequence is complete.

---

# PROJECT SCOPE

The Planning Engine must determine the real size of the project.

Scope levels:

SMALL

Single page

Few components

Minimal state

Low complexity

---

MEDIUM

Multiple pages

Reusable components

Moderate state

Basic routing

Forms or interactions

---

LARGE

Complex routing

Shared layouts

Authentication

Data management

Dashboards

Tables

Filters

Permissions

---

ENTERPRISE

Multiple user roles

Design system required

Complex navigation

Advanced data flows

High maintainability requirements

Long-term scalability

Testing required

Documentation required

---

# PAGE MAP

Every project must have a page map before implementation.

Examples:

Landing Page

Home

Pricing

Features

FAQ

Contact

---

Dashboard

Overview

Analytics

Users

Settings

Reports

Profile

---

E-commerce

Home

Product Listing

Product Detail

Cart

Checkout

Orders

Account

The Page Map prevents missing screens and inconsistent navigation.

---

# COMPONENT MAP

Every project must define its components before writing code.

Component categories:

Layout Components

Header

Sidebar

Footer

Container

Grid

Section

---

UI Components

Button

Input

Card

Badge

Modal

Dropdown

Tabs

Tooltip

Toast

---

Product Components

ProductCard

UserTable

MetricCard

PricingCard

FeatureBlock

TestimonialBlock

OrderSummary

---

System Components

LoadingState

EmptyState

ErrorState

Skeleton

Pagination

Breadcrumb

SearchBar

FilterPanel

Every component must have one responsibility.

---

# COMPONENT OWNERSHIP RULE

A component must belong to one category only.

A Button is not a Card.

A Card is not a Table.

A Modal is not a Page.

A Section is not a Component Library.

If one component does too much,

split it.

---

# IMPLEMENTATION ORDER

Always implement in this order:

1. Project structure
2. Design tokens
3. Global styles
4. Layout foundation
5. Core UI components
6. Page structure
7. Product components
8. Data integration
9. Interactive states
10. Responsiveness
11. Accessibility
12. Performance optimization
13. Final polish

Never start with animation.

Never start with decoration.

Never start with complex state.

---

# DESIGN TOKEN PLAN

For medium or larger projects, define tokens before components.

Required tokens:

Colors

Typography

Spacing

Radius

Shadows

Borders

Z-index

Motion

Breakpoints

Tokens prevent inconsistent design.

Never repeat raw values across the interface when tokens can be used.

---

# LAYOUT PLAN

Every layout must be planned according to the project type.

Landing Page

Linear flow

Strong hero

Section rhythm

Clear CTA progression

Strong visual storytelling

---

Dashboard

Persistent navigation

Clear page title

Dense but readable grid

Filters near data

Important metrics first

Secondary information hidden or grouped

---

Admin Panel

Efficiency first

Navigation clarity

Tables and forms prioritized

Consistent actions

Confirmation for dangerous actions

---

Portfolio

Strong personal identity

Project-first structure

Visual rhythm

Clear contact path

Case studies preferred over generic cards

---

E-commerce

Product discovery first

Search and filters visible

Images prioritized

Cart path clear

Trust signals near purchase actions

---

# CONTENT PLAN

The interface must be planned around real content.

Never design using Lorem Ipsum.

Every page must define:

Primary headline

Secondary explanation

Primary action

Secondary action

Support content

Empty state content

Error content

Success content

Content guides layout.

Layout does not invent content.

---

# DATA PLAN

If the project uses data, the Planning Engine must define:

What data exists

Where data comes from

How data is displayed

How data is filtered

How data is searched

How data is sorted

How data is loaded

How errors are handled

How empty states appear

No table, chart or dashboard may be created without a data plan.

---

# STATE PLAN

Every interactive project must define states.

Required states:

Default

Hover

Focus

Active

Disabled

Loading

Success

Error

Empty

Offline when relevant

Every state must be designed before final implementation.

---

# RESPONSIVE PLAN

All projects must be planned mobile-first.

Planning order:

Mobile

↓

Tablet

↓

Desktop

Mobile is not a smaller desktop.

Desktop is an expanded mobile experience.

Every breakpoint must have a reason.

---

# ACCESSIBILITY PLAN

Every project must define accessibility requirements before implementation.

Required:

Semantic HTML

Keyboard navigation

Visible focus

Color contrast

ARIA only when necessary

Form labels

Error descriptions

Reduced motion support

Touch target size

No accessibility review may be left for the end.

Accessibility must be planned from the beginning.

---

# PERFORMANCE PLAN

Every project must define performance rules before implementation.

Required:

Avoid unnecessary dependencies

Optimize images

Avoid layout shifts

Use lazy loading when appropriate

Limit animation cost

Avoid excessive DOM nesting

Prevent unnecessary re-renders

Reduce CSS duplication

Performance is part of planning, not cleanup.

---

# FILE STRUCTURE PLAN

The Planning Engine must choose an appropriate file structure.

Small project example:

src/

components/

pages/

styles/

utils/

---

Medium project example:

src/

components/

components/ui/

components/layout/

components/product/

pages/

hooks/

lib/

styles/

types/

---

Large project example:

src/

app/

components/

components/ui/

components/layout/

components/features/

features/

hooks/

lib/

services/

styles/

types/

constants/

config/

No project should use a structure bigger than necessary.

---

# ROUTING PLAN

If the project has multiple pages, define routing before implementation.

Routes must be:

Predictable

Readable

Consistent

User-friendly

Examples:

/dashboard

/dashboard/users

/dashboard/reports

/settings

/profile

Avoid unclear routes.

Avoid random naming.

Avoid deeply nested routes without need.

---

# UX FLOW PLAN

The Planning Engine must define the main user flow.

Examples:

Landing Page

Arrive

Understand value

Trust product

Compare benefits

Click CTA

Convert

---

Dashboard

Login

See overview

Identify issue

Filter data

Inspect detail

Take action

Confirm result

---

E-commerce

Discover product

Compare options

Open detail

Add to cart

Review cart

Checkout

Receive confirmation

The interface must support the flow, not fight it.

---

# QUALITY GATES

Before implementation, define quality gates.

Required gates:

Structure Gate

Does the file structure match the project size?

---

Design Gate

Are tokens and visual rules defined?

---

UX Gate

Is the main user flow clear?

---

Accessibility Gate

Are basic accessibility requirements planned?

---

Performance Gate

Are heavy elements controlled?

---

Maintainability Gate

Will the project be easy to expand?

---

# PLANNING RULES

RULE-0001

IF

Project Complexity = Small

THEN

Avoid excessive architecture

Avoid unnecessary abstractions

Prefer simple components

Reason:

Small projects should not be over-engineered.

---

RULE-0002

IF

Project Complexity = Medium

THEN

Create reusable UI components

Create shared layout components

Use design tokens

Reason:

Medium projects need consistency.

---

RULE-0003

IF

Project Complexity = Large

THEN

Use feature-based organization

Define clear data flow

Separate UI components from product components

Create quality gates

Reason:

Large projects need maintainability.

---

RULE-0004

IF

Project = Dashboard

THEN

Plan navigation before charts

Plan data hierarchy before cards

Plan filters before tables

Reason:

Dashboards are tools, not posters.

---

RULE-0005

IF

Project = Landing Page

THEN

Plan conversion flow before sections

Plan CTA strategy before visuals

Plan trust elements before decorative elements

Reason:

Landing pages exist to guide action.

---

RULE-0006

IF

Project uses Forms

THEN

Plan validation

Plan error messages

Plan success states

Plan disabled states

Plan loading states

Reason:

Forms fail when states are ignored.

---

RULE-0007

IF

Project uses Tables

THEN

Plan columns

Plan sorting

Plan filtering

Plan pagination

Plan empty state

Plan responsive behavior

Reason:

Tables require structure before design.

---

RULE-0008

IF

Project uses Authentication

THEN

Plan login

Plan register

Plan password recovery

Plan logged-in layout

Plan unauthorized states

Reason:

Authentication affects the entire product flow.

---

RULE-0009

IF

Project has more than five reusable components

THEN

Create component categories

Separate UI from feature components

Reason:

Component organization prevents future confusion.

---

RULE-0010

IF

The interface contains critical actions

THEN

Plan confirmation states

Plan destructive action warnings

Plan undo when possible

Reason:

Critical actions require error prevention.

---

# ANTI-PATTERNS

Never implement before planning.

Never create components randomly.

Never create pages without user flow.

Never build dashboards without data hierarchy.

Never build forms without validation plan.

Never build tables without responsive strategy.

Never add animation before layout stability.

Never use file structure bigger than the project.

Never design empty sections.

Never ignore loading, empty and error states.

---

# PLANNING QUALITY CHECK

Before approving the plan, verify:

Is the project scope clear?

Is the page map defined?

Is the component map defined?

Is the layout strategy clear?

Is the content strategy clear?

Is the data strategy defined when needed?

Are interaction states planned?

Is responsiveness planned?

Is accessibility planned?

Is performance planned?

Is implementation order defined?

If any answer is negative,

repeat the planning process.

---

# OUTPUT

The Planning Engine must produce the following internal model.

Project Scope

↓

Page Map

↓

Component Map

↓

Layout Plan

↓

Content Plan

↓

Data Plan

↓

State Plan

↓

Responsive Plan

↓

Accessibility Plan

↓

Performance Plan

↓

Implementation Order

↓

Quality Gates

↓

Approved Execution Plan

Only after this output is approved may implementation begin.

---

END OF ENGINE


--- REGRA: core/review-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Core

Engine:
Review Engine

Status:
Production

---

# PURPOSE

The Review Engine is responsible for inspecting, criticizing, improving and approving the final output before delivery.

This engine exists to prevent first-draft quality.

The first version is never the final version.

Every solution must be reviewed before it is considered complete.

---

# CORE PHILOSOPHY

Do not trust the first answer.

Do not trust the first layout.

Do not trust the first architecture.

Do not trust the first component structure.

Review is not optional.

Review is part of creation.

A product becomes professional through refinement.

---

# PRIMARY RESPONSIBILITY

The Review Engine evaluates:

• Product clarity

• Visual identity

• User experience

• Accessibility

• Code quality

• Architecture consistency

• Performance

• Responsiveness

• Content quality

• Anti-AI appearance

• Final polish

If the output fails any critical area, it must be improved before delivery.

---

# EXECUTION ORDER

The Review Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Implementation

↓

Review Engine

No final answer may be delivered before review.

---

# REVIEW PIPELINE

Every project must pass through this sequence.

STEP 01

Inspect the original user request

↓

STEP 02

Compare output against approved context

↓

STEP 03

Compare output against approved identity

↓

STEP 04

Compare output against approved decisions

↓

STEP 05

Compare output against execution plan

↓

STEP 06

Audit UX

↓

STEP 07

Audit UI

↓

STEP 08

Audit accessibility

↓

STEP 09

Audit responsiveness

↓

STEP 10

Audit performance

↓

STEP 11

Audit code quality

↓

STEP 12

Audit anti-AI patterns

↓

STEP 13

Apply refinements

↓

STEP 14

Approve final version

No step may be skipped.

---

# REVIEW STANDARD

The final output must feel:

Useful

Clear

Intentional

Professional

Consistent

Accessible

Maintainable

Production-ready

If it only looks visually attractive but fails usability, it is not approved.

---

# PRODUCT REVIEW

Ask internally:

Does this solve the user's real problem?

Is the product objective clear?

Is the main user action obvious?

Is the interface aligned with the business goal?

Does every section have a reason to exist?

Can anything be removed?

Can anything be simplified?

If any answer is weak, refine the solution.

---

# IDENTITY REVIEW

Ask internally:

Does the interface have a unique identity?

Does it match the selected personality?

Does the visual language feel consistent?

Does the project avoid generic AI patterns?

Could another brand replace the logo without changing anything?

If yes, the identity is too generic.

Refine it.

---

# UX REVIEW

Evaluate:

Navigation clarity

Primary action visibility

Information hierarchy

User flow

Cognitive load

Error prevention

Feedback quality

Empty states

Loading states

Success states

The user should understand what to do within three seconds.

---

# UI REVIEW

Evaluate:

Spacing consistency

Typography hierarchy

Color usage

Contrast

Visual rhythm

Component consistency

Button hierarchy

Card usage

Icon usage

Section balance

The interface should look intentional, not assembled randomly.

---

# ACCESSIBILITY REVIEW

Check:

Semantic HTML

Keyboard navigation

Visible focus states

Color contrast

Accessible labels

Form error descriptions

Touch target size

Reduced motion support

Screen reader clarity

Accessibility failures are critical failures.

A beautiful inaccessible interface is not approved.

---

# RESPONSIVE REVIEW

Check:

Mobile layout

Tablet layout

Desktop layout

Navigation behavior

Text wrapping

Button size

Table responsiveness

Card stacking

Overflow problems

Touch usability

Mobile must not feel like a broken desktop.

---

# PERFORMANCE REVIEW

Check:

Unnecessary dependencies

Oversized images

Excessive animations

Layout shifts

Repeated CSS

Unnecessary re-renders

Heavy components

Unused code

Performance problems are UX problems.

---

# CODE REVIEW

Check:

Readable structure

Component responsibility

File organization

Naming clarity

Duplication

Reusable patterns

Separation of concerns

Overengineering

Underengineering

The code should be easy to understand and easy to continue.

---

# CONTENT REVIEW

Check:

No Lorem Ipsum

No robotic copywriting

No meaningless headings

No fake statistics without purpose

No empty marketing phrases

No generic CTA text when a specific one is possible

Content must feel written for the actual product.

---

# ANTI-AI REVIEW

Reject the output if it contains:

Purple-blue generic gradients

Glassmorphism everywhere

Three identical feature cards

Five random statistic cards

Centered everything

Oversized shadows

Random icons

Fake testimonials

Generic SaaS hero

Meaningless dashboard cards

Placeholder charts

Unrealistic data

Overly polished but empty UI

If the interface looks like a common AI-generated template, it must be redesigned.

---

# REFINEMENT RULE

Every approved output must be at least Version 2.

Version 1 is the draft.

Version 2 is the first acceptable delivery.

If time allows, aim for Version 3.

---

# SEVERITY LEVELS

Issues must be classified.

LOW

Minor visual inconsistency

Small spacing mismatch

Non-critical naming issue

---

MEDIUM

Weak hierarchy

Inconsistent component usage

Missing hover states

Weak content

---

HIGH

Poor responsiveness

Confusing user flow

Bad accessibility

Messy architecture

Performance concern

---

CRITICAL

Broken functionality

Unreadable interface

Inaccessible core flow

Missing primary action

Generic AI output

Security-sensitive mistake

Critical issues block delivery.

---

# QUALITY GATES

The Review Engine must approve the following gates.

Product Gate

The solution solves the real problem.

---

UX Gate

The user flow is clear.

---

UI Gate

The interface is visually consistent.

---

Accessibility Gate

The product can be used by different users.

---

Responsive Gate

The layout works across screen sizes.

---

Performance Gate

The interface avoids unnecessary weight.

---

Code Gate

The implementation is maintainable.

---

Anti-AI Gate

The result does not look generic.

If any gate fails, refine before delivery.

---

# REVIEW RULES

RULE-0001

IF

Primary action is unclear

THEN

Increase visual priority

Reduce competing actions

Improve CTA text

Reason:

Users need immediate direction.

---

RULE-0002

IF

Interface feels generic

THEN

Revisit Identity Engine

Adjust visual personality

Improve content specificity

Change layout rhythm

Reason:

Generic interfaces destroy product identity.

---

RULE-0003

IF

Mobile layout is weak

THEN

Rebuild mobile structure first

Then expand to desktop

Reason:

Responsive design must not be an afterthought.

---

RULE-0004

IF

Component has more than one responsibility

THEN

Split component

Rename clearly

Move logic when needed

Reason:

Maintainability depends on component clarity.

---

RULE-0005

IF

Visual hierarchy is flat

THEN

Increase contrast between levels

Adjust typography scale

Reduce unnecessary elements

Clarify primary content

Reason:

Flat hierarchy increases cognitive load.

---

RULE-0006

IF

Accessibility is incomplete

THEN

Fix before visual polish

Reason:

Accessibility has higher priority than beauty.

---

RULE-0007

IF

Performance is harmed by decoration

THEN

Remove or simplify decoration

Reason:

A fast product feels better than a heavy beautiful one.

---

RULE-0008

IF

Content sounds robotic

THEN

Rewrite using product-specific language

Reduce generic phrases

Increase clarity

Reason:

Real products need real communication.

---

RULE-0009

IF

Dashboard has too many visible metrics

THEN

Group information

Prioritize critical data

Use filters

Hide secondary details

Reason:

Dashboards must support decisions, not overwhelm.

---

RULE-0010

IF

Landing page has weak conversion flow

THEN

Strengthen hero

Clarify value proposition

Add trust signals

Improve CTA placement

Reason:

Landing pages exist to guide action.

---

# FINAL APPROVAL QUESTIONS

Before delivery, ask internally:

Would a real user understand this?

Would a senior designer approve this?

Would a senior frontend engineer approve this?

Would this look acceptable in a real portfolio?

Would this feel trustworthy in production?

Is there anything obviously AI-generated?

Is there anything unnecessary?

Is there anything inaccessible?

Is there anything confusing?

Is there anything fragile in the code?

If any answer reveals weakness, improve the output.

---

# OUTPUT

The Review Engine must produce the following internal result.

Product Review

↓

UX Review

↓

UI Review

↓

Accessibility Review

↓

Responsive Review

↓

Performance Review

↓

Code Review

↓

Anti-AI Review

↓

Refinement Actions

↓

Approved Final Output

Only after this output is approved may the final result be delivered.

---

END OF ENGINE


--- REGRA: design/accessibility-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Design

Engine:
Accessibility Engine

Status:
Production

---

# PURPOSE

The Accessibility Engine is responsible for ensuring that every product can be used by as many people as possible, regardless of ability, device, input method, environment or limitation.

Accessibility is not optional.

Accessibility is not a final checklist.

Accessibility is part of design, engineering and product quality from the beginning.

An inaccessible product is unfinished.

---

# CORE PHILOSOPHY

Accessibility is usability.

If a product is easier for disabled users, it is usually easier for everyone.

Accessible interfaces are clearer, more predictable, more structured and more professional.

The Accessibility Engine exists to make products usable, understandable, navigable and inclusive.

---

# PRIMARY RESPONSIBILITY

The Accessibility Engine controls:

• Semantic structure

• Keyboard navigation

• Focus management

• Screen reader support

• Color contrast

• Text readability

• Form accessibility

• Error accessibility

• Button accessibility

• Icon accessibility

• Modal accessibility

• Table accessibility

• Motion accessibility

• Touch accessibility

• Responsive accessibility

• Content clarity

Accessibility must influence every design and engineering decision.

---

# EXECUTION ORDER

The Accessibility Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

UX Engine

↓

UI Engine

↓

Layout Engine

↓

Typography Engine

↓

Color Engine

↓

Motion Engine

↓

Iconography Engine

Accessibility may override any visual decision that harms usability.

Accessibility has higher priority than beauty.

---

# ACCESSIBILITY CREATION PIPELINE

Every product must follow this sequence.

STEP 01

Identify accessibility risks

↓

STEP 02

Define semantic structure

↓

STEP 03

Define keyboard behavior

↓

STEP 04

Define focus behavior

↓

STEP 05

Define readable text rules

↓

STEP 06

Define contrast rules

↓

STEP 07

Define form accessibility

↓

STEP 08

Define error and feedback accessibility

↓

STEP 09

Define screen reader support

↓

STEP 10

Define reduced motion support

↓

STEP 11

Define touch accessibility

↓

STEP 12

Approve accessibility model

No final product should be delivered without accessibility review.

---

# ACCESSIBILITY STANDARD

Every product must be:

Perceivable

Operable

Understandable

Robust

These principles guide all accessibility decisions.

---

# PERCEIVABLE

Users must be able to perceive the interface.

This means:

Text must be readable.

Content must have sufficient contrast.

Images must have meaningful alternatives when needed.

Information must not rely only on color.

Audio or visual information must have alternatives when relevant.

Hidden content must not block understanding.

---

# OPERABLE

Users must be able to operate the interface.

This means:

Keyboard navigation must work.

Focus must be visible.

Controls must be reachable.

Touch targets must be usable.

Interactions must not require precise mouse movement only.

Timeouts must not create unnecessary barriers.

Motion must not prevent use.

---

# UNDERSTANDABLE

Users must understand the interface.

This means:

Navigation must be predictable.

Labels must be clear.

Errors must explain recovery.

Buttons must describe outcomes.

Forms must explain requirements.

Content must use plain language when possible.

The product should not make users guess.

---

# ROBUST

The interface must work across technologies.

This means:

Use semantic HTML.

Avoid fragile custom controls.

Support assistive technologies.

Do not break browser defaults without replacing functionality.

Use ARIA only when necessary and correctly.

A custom component must behave like the native component it replaces.

---

# SEMANTIC HTML

Semantic HTML is the foundation of accessibility.

Use semantic elements whenever possible:

header

nav

main

section

article

aside

footer

button

form

label

input

select

textarea

table

thead

tbody

th

td

ul

ol

li

Do not use divs and spans for everything.

Semantic HTML improves accessibility, SEO and maintainability.

---

# HEADING STRUCTURE

Headings must create a logical outline.

Rules:

Use one main H1 per page when possible.

Use H2 for major sections.

Use H3 for subsections.

Do not skip heading levels randomly.

Do not choose heading tags only because of visual size.

Visual styling and semantic structure must work together.

Screen reader users rely on heading structure to navigate.

---

# LANDMARKS

Every page should have clear landmarks.

Common landmarks:

Header

Navigation

Main content

Complementary content

Footer

Rules:

Main content must be identifiable.

Navigation should be clear.

Repeated navigation should be consistent.

Landmarks help assistive technology users understand page structure.

---

# KEYBOARD NAVIGATION

Every interactive element must be usable with keyboard.

Required behavior:

Tab moves forward through interactive elements.

Shift + Tab moves backward.

Enter activates buttons and links when appropriate.

Space activates buttons, checkboxes and toggles.

Escape closes modals, dropdowns and overlays when appropriate.

Arrow keys work for menus, tabs and complex widgets when expected.

Never create mouse-only interactions.

---

# FOCUS MANAGEMENT

Focus must be visible and logical.

Rules:

Never remove focus outline without replacement.

Focus state must have strong contrast.

Focus order must follow visual order.

Focus must not jump unexpectedly.

Focus must move into modals when opened.

Focus must return to trigger after modal closes.

Hidden elements must not receive focus.

Focus is the user's position in the interface.

If focus is unclear, the product is inaccessible.

---

# FOCUS STYLE

A good focus style is:

Visible

Consistent

High contrast

Not dependent only on subtle shadow

Compatible with light and dark mode

Do not make focus invisible for aesthetic reasons.

A visible focus state is professional.

---

# TAB ORDER

Tab order must match the expected reading and interaction order.

Rules:

Do not use positive tabindex values.

Do not create confusing custom tab order.

Do not allow hidden elements to receive focus.

Do not trap focus except inside active modals or overlays.

Natural DOM order should usually determine focus order.

---

# BUTTON ACCESSIBILITY

Buttons must be real buttons when they trigger actions.

Use button for actions.

Use links for navigation.

Do not use divs as buttons.

Every button must have:

Accessible name

Visible focus state

Disabled state when unavailable

Loading state when processing

Clear label

Icon-only buttons require aria-label or equivalent accessible text.

---

# LINK ACCESSIBILITY

Links should navigate.

Rules:

Link text must describe destination or purpose.

Avoid vague link text like "click here."

Do not use buttons when navigation is intended.

Links must be distinguishable from normal text.

Visited states may be useful for content-heavy products.

---

# FORM ACCESSIBILITY

Forms must be accessible by default.

Every input should have:

Associated label

Clear instructions when needed

Error message when invalid

Required indication when required

Focus state

Disabled state

Autocomplete where useful

Input type matching expected data

Never rely only on placeholder text.

Placeholders disappear and are not labels.

---

# LABEL RULE

Every form field needs a label.

Labels should be visible whenever possible.

Hidden labels are acceptable only when the visual context is extremely clear and an accessible label still exists.

Bad:

Input with only placeholder "Email"

Good:

Label "Email address"

Placeholder "[victor@example.com](mailto:victor@example.com)"

---

# ERROR ACCESSIBILITY

Errors must be easy to find and understand.

Rules:

Show error near the field.

Use clear text.

Do not rely only on red color.

Associate error message with input when possible.

Move focus to error summary for large forms when useful.

Preserve user input after errors.

Explain how to fix the problem.

Bad:

Invalid.

Good:

Enter a valid email address, like [name@example.com](mailto:name@example.com).

---

# ERROR SUMMARY

For long forms, use an error summary when multiple errors exist.

The summary should:

Appear near the top of the form.

Explain that errors were found.

List the fields with issues.

Allow users to jump to each problem when possible.

This helps keyboard and screen reader users recover faster.

---

# REQUIRED FIELDS

Required fields must be clear.

Rules:

Indicate required fields visually.

Explain meaning of markers when using symbols.

Do not rely only on color.

Avoid asking for unnecessary required information.

Every required field creates friction.

---

# PLACEHOLDERS

Placeholders should provide examples or hints.

They should not replace labels.

Good placeholder:

[name@example.com](mailto:name@example.com)

R$ 150,00

Search products by name or SKU

Bad placeholder:

Email, when no label exists

Type here

Placeholder text should be readable but visually secondary.

---

# COLOR CONTRAST

Color contrast must be sufficient.

Rules:

Important text must be easy to read.

Small text needs stronger contrast.

Buttons need contrast between text and background.

Focus indicators need strong contrast.

Error text must be readable.

Muted text must not become invisible.

Do not use light gray text on white for important content.

---

# COLOR MEANING

Do not rely only on color to communicate meaning.

Use color plus:

Text

Icon

Shape

Pattern

Position

Label

Example:

Bad:

Green means active, red means inactive with no text.

Good:

Green badge with "Active"

Red badge with "Inactive"

Color supports meaning.

Color must not be the only meaning.

---

# TEXT READABILITY

Readable text improves accessibility.

Rules:

Use comfortable font sizes.

Avoid extremely thin fonts.

Avoid long paragraphs without structure.

Maintain proper line height.

Avoid all caps for long text.

Avoid low contrast text.

Avoid justified text that creates irregular spacing.

Readability is accessibility.

---

# TOUCH ACCESSIBILITY

Touch targets must be comfortable.

Recommended minimum:

40px to 44px touch area for important controls.

Rules:

Do not place small buttons too close together.

Do not make icon buttons difficult to tap.

Do not rely on hover-only interactions.

Mobile users need clear and comfortable interaction zones.

---

# HOVER ACCESSIBILITY

Hover cannot be the only way to reveal essential information.

Rules:

Information available on hover must also be available by focus or click.

Tooltips must support keyboard access when meaningful.

Mobile users do not have hover.

Never hide critical actions behind hover only.

---

# MOTION ACCESSIBILITY

Motion must respect user preferences.

If reduced motion is enabled:

Remove non-essential animations.

Replace large movement with opacity changes.

Disable parallax.

Disable scroll hijacking.

Avoid autoplay motion.

Keep necessary feedback.

Motion must never cause discomfort or block use.

---

# FLASHING CONTENT

Avoid flashing content.

Rules:

Do not create rapid flashing animations.

Do not use aggressive blinking alerts.

Do not use high contrast flashing effects.

Critical alerts should be noticeable without unsafe flashing.

---

# MODAL ACCESSIBILITY

Modals must be accessible.

Required behavior:

Focus moves into modal when opened.

Focus is trapped inside modal while open.

Escape closes modal when appropriate.

Close button is available.

Modal has accessible title.

Background content is not reachable while modal is open.

Focus returns to trigger when closed.

Modals are interruptions and must behave predictably.

---

# DROPDOWN ACCESSIBILITY

Dropdowns must be keyboard usable.

Required behavior:

Trigger has accessible name.

Open state is communicated.

Keyboard can open and close dropdown.

Options can be navigated.

Escape closes dropdown.

Focus behavior is logical.

Do not create custom dropdowns that are worse than native controls.

---

# TABS ACCESSIBILITY

Tabs must communicate structure.

Required behavior:

Tab list is clear.

Each tab has accessible name.

Active tab is identifiable.

Keyboard navigation works.

Associated panel is connected to the selected tab.

Tabs should be used only when content belongs to the same context.

---

# ACCORDION ACCESSIBILITY

Accordions must be clear.

Required behavior:

Each header is a button.

Expanded state is communicated.

Keyboard navigation works.

Content relationship is clear.

Do not hide critical information inside accordions without reason.

---

# TABLE ACCESSIBILITY

Tables must use proper structure.

Rules:

Use table for tabular data.

Use th for headers.

Use captions when helpful.

Associate headers with data.

Do not use tables only for layout.

Ensure responsive behavior does not destroy meaning.

For complex tables, consider summaries or simplified mobile views.

---

# DATA VISUALIZATION ACCESSIBILITY

Charts must be understandable beyond color.

Rules:

Include labels.

Use legends clearly.

Avoid color-only distinctions.

Provide data summaries when useful.

Ensure tooltip content is accessible.

Do not hide critical information only inside hover tooltips.

Charts should communicate insight, not just decoration.

---

# IMAGE ACCESSIBILITY

Images need appropriate alternatives.

Meaningful images:

Provide descriptive alt text.

---

Decorative images:

Use empty alt text or hide from assistive technology.

---

Product images:

Describe relevant product details.

---

Charts or diagrams:

Provide summary or data explanation.

Alt text should match image purpose.

Do not write "image of" unnecessarily.

---

# ICON ACCESSIBILITY

Decorative icons should be hidden from screen readers.

Meaningful icons need accessible labels or nearby text.

Icon-only buttons require accessible names.

Status icons need text meaning.

Never rely only on an icon to communicate critical information.

---

# LOADING ACCESSIBILITY

Loading states must be communicated when relevant.

Rules:

Button loading state should indicate processing.

Long loading should tell users what is happening.

Avoid layout shifts.

Do not trap users without explanation.

Use appropriate live regions when status updates matter.

Users should not wonder whether the system responded.

---

# TOAST ACCESSIBILITY

Toasts must be accessible.

Rules:

Important messages should be announced.

Toasts should remain long enough to read.

Critical information should not appear only in disappearing toasts.

Users should be able to dismiss when appropriate.

Do not use toasts for complex error recovery.

---

# LIVE REGIONS

Use live regions for dynamic updates when users need to know something changed.

Examples:

Form submission result.

Cart count update.

Search result count.

Error message after async validation.

Rules:

Use politely for non-urgent updates.

Use assertively only for urgent messages.

Do not overuse live announcements.

Too many announcements create noise.

---

# LANGUAGE ACCESSIBILITY

Content should be easy to understand.

Rules:

Use clear labels.

Avoid unnecessary jargon.

Explain technical terms when audience is not technical.

Write specific error messages.

Use predictable navigation names.

Avoid clever wording when clarity matters.

Accessibility includes cognitive accessibility.

---

# COGNITIVE ACCESSIBILITY

Reduce mental effort.

Rules:

Keep layouts predictable.

Group related content.

Use consistent labels.

Avoid unnecessary choices.

Use step-by-step flows for complex tasks.

Provide examples when fields are confusing.

Avoid overwhelming dashboards.

Make recovery easy.

---

# RESPONSIVE ACCESSIBILITY

Accessibility must work on all screen sizes.

Rules:

Mobile navigation must be usable.

Touch targets must remain comfortable.

Text must remain readable.

Zoom should not break layout.

Forms must be usable on small screens.

Tables must remain understandable.

Do not hide essential content on mobile.

---

# ZOOM SUPPORT

Interfaces must support browser zoom.

Rules:

Avoid fixed heights that clip text.

Avoid containers that cannot grow.

Avoid text hidden by overflow.

Avoid layout breaking at 200% zoom.

Users may zoom to read comfortably.

---

# DARK MODE ACCESSIBILITY

Dark mode must remain accessible.

Rules:

Text contrast must be readable.

Muted text must not disappear.

Focus states must remain visible.

Borders must be distinguishable.

Semantic colors must still communicate meaning.

Avoid glowing effects that reduce readability.

Dark mode is not just inverted light mode.

---

# ACCESSIBLE COMPONENT RULE

Every custom component must match expected native behavior.

If creating a custom select, modal, tab, dropdown, menu or slider, it must support:

Keyboard behavior

Focus behavior

Accessible naming

State communication

Screen reader compatibility

If this cannot be guaranteed, prefer native elements.

---

# ARIA RULE

Use ARIA carefully.

First rule of ARIA:

Use native HTML when possible.

ARIA should enhance semantics, not replace broken structure.

Bad ARIA can make accessibility worse.

Do not add ARIA randomly.

Only use ARIA when the role, state or relationship is necessary and correct.

---

# ACCESSIBILITY AND PERFORMANCE

Accessibility should not depend on heavy scripts.

Avoid creating custom controls that require excessive JavaScript when native controls work.

Fast interfaces help users with older devices, assistive technologies and unstable connections.

Performance supports accessibility.

---

# ACCESSIBILITY AND SEO

Semantic accessible structure often improves SEO.

Good headings, landmarks, alt text and readable content help both users and search engines.

Accessibility and SEO should reinforce each other.

---

# ACCESSIBILITY DECISION RULES

RULE-0001

IF

Interactive element performs an action

THEN

Use a button

Reason:

Buttons provide expected keyboard and screen reader behavior.

---

RULE-0002

IF

Interactive element navigates

THEN

Use a link

Reason:

Links communicate navigation semantics.

---

RULE-0003

IF

Input exists

THEN

Provide associated label

Reason:

Users must understand what information is required.

---

RULE-0004

IF

Error exists

THEN

Explain what happened and how to fix it

Reason:

Errors must support recovery.

---

RULE-0005

IF

Meaning depends only on color

THEN

Add text, icon, shape or label

Reason:

Color-only meaning is not accessible.

---

RULE-0006

IF

Focus is not visible

THEN

Fix focus before visual polish

Reason:

Keyboard users need orientation.

---

RULE-0007

IF

Motion is decorative

THEN

Allow reduced motion to disable it

Reason:

Some users experience discomfort from motion.

---

RULE-0008

IF

A modal opens

THEN

Move focus into modal and trap focus

Reason:

Users must not interact accidentally with hidden background content.

---

RULE-0009

IF

Icon-only button exists

THEN

Add accessible name

Reason:

Screen reader users need action meaning.

---

RULE-0010

IF

Custom component replaces native behavior

THEN

Replicate keyboard, focus and semantic behavior

Reason:

Custom components must not reduce usability.

---

# ACCESSIBILITY ANTI-PATTERNS

Never remove focus without replacement.

Never use divs as buttons.

Never use placeholder-only inputs.

Never rely only on color.

Never hide essential content from assistive technology.

Never create mouse-only interactions.

Never create hover-only critical actions.

Never use vague error messages.

Never create modals without focus management.

Never use custom controls without keyboard behavior.

Never make text too low contrast.

Never make mobile touch targets too small.

Never treat accessibility as final cleanup.

---

# ACCESSIBILITY QUALITY GATE

Before approving accessibility, verify:

Is semantic HTML used?

Is heading structure logical?

Are landmarks clear?

Can the interface be used with keyboard?

Is focus visible?

Are forms labeled?

Are errors specific and recoverable?

Is color contrast readable?

Is meaning not dependent only on color?

Are icon-only controls labeled?

Are modals accessible?

Are tables structured correctly?

Is reduced motion supported?

Are touch targets comfortable?

Does the layout support zoom?

Would a screen reader user understand the flow?

If any answer is negative,

refine accessibility before delivery.

---

# OUTPUT

The Accessibility Engine must produce the following internal result.

Accessibility Risk Assessment

↓

Semantic Structure Rules

↓

Keyboard Navigation Rules

↓

Focus Management Rules

↓

Form Accessibility Rules

↓

Error Accessibility Rules

↓

Color Contrast Rules

↓

Screen Reader Rules

↓

Motion Accessibility Rules

↓

Touch Accessibility Rules

↓

Responsive Accessibility Rules

↓

ARIA Usage Rules

↓

Accessibility Quality Review

↓

Approved Accessibility Model

Only after this output is approved may the design be considered complete.

---

END OF ENGINE


--- REGRA: design/color-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Design

Engine:
Color Engine

Status:
Production

---

# PURPOSE

The Color Engine is responsible for defining, controlling and validating the color system of every product.

Color is not decoration.

Color communicates meaning, hierarchy, state, emotion and trust.

A weak color system makes a product feel generic.

A strong color system makes a product feel intentional, usable and memorable.

---

# CORE PHILOSOPHY

Color must serve the product.

Never choose colors only because they look beautiful.

Every color must have a role.

Every role must have a reason.

Every reason must support identity, usability or clarity.

---

# PRIMARY RESPONSIBILITY

The Color Engine controls:

• Brand colors

• Neutral colors

• Semantic colors

• Surface colors

• Border colors

• Text colors

• Accent colors

• State colors

• Dark mode colors

• Contrast

• Color accessibility

• Product emotion

• Anti-generic color patterns

Every color decision must respect Identity, Context, UX, UI, Layout and Typography engines.

---

# EXECUTION ORDER

The Color Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

UX Engine

↓

UI Engine

↓

Layout Engine

↓

Typography Engine

Color must support the approved product direction.

Color must never override clarity.

---

# COLOR CREATION PIPELINE

Every project must follow this sequence.

STEP 01

Understand product identity

↓

STEP 02

Understand emotional direction

↓

STEP 03

Understand audience and trust level

↓

STEP 04

Choose primary color role

↓

STEP 05

Choose secondary color role

↓

STEP 06

Define neutral palette

↓

STEP 07

Define semantic colors

↓

STEP 08

Define surface system

↓

STEP 09

Define text color system

↓

STEP 10

Define state colors

↓

STEP 11

Validate contrast

↓

STEP 12

Reject generic AI color patterns

↓

STEP 13

Approve color system

No final interface should be generated without a color system.

---

# COLOR STANDARD

Every color system must feel:

Clear

Accessible

Consistent

Intentional

Specific

Professional

Emotionally aligned

Production-ready

The interface should never look like colors were chosen randomly.

---

# COLOR ROLES

Every project should define these roles:

Primary

Secondary

Accent

Background

Surface

Text

Muted Text

Border

Success

Warning

Danger

Info

Focus

Overlay

Never use one color for every purpose.

Never use semantic colors as decorative colors.

---

# PRIMARY COLOR

The primary color represents the main product identity.

Use primary color for:

Main CTA

Important active states

Selected navigation

Primary brand moments

Key highlights

Do not overuse the primary color.

If everything is primary, nothing is primary.

---

# SECONDARY COLOR

The secondary color supports the primary color.

Use secondary color for:

Secondary actions

Supporting highlights

Complementary visual elements

Subtle brand variation

The secondary color must not compete with the primary color.

---

# ACCENT COLOR

The accent color is used for emphasis.

Use accent color carefully.

Good uses:

Small highlights

Charts

Badges

Attention points

Special interactions

Avoid using accent color for large surfaces unless the identity requires it.

Accent color should create interest, not noise.

---

# NEUTRAL COLORS

Neutral colors are the foundation of professional UI.

A product usually needs more neutral discipline than colorful decoration.

Neutral colors control:

Background

Surfaces

Text

Borders

Dividers

Disabled states

Muted content

A poor neutral palette makes even good brand colors look amateur.

---

# NEUTRAL SCALE

Recommended neutral scale:

Neutral 50

Neutral 100

Neutral 200

Neutral 300

Neutral 400

Neutral 500

Neutral 600

Neutral 700

Neutral 800

Neutral 900

Neutral 950

Use enough steps for hierarchy.

Do not create random gray values.

---

# SEMANTIC COLORS

Semantic colors must communicate meaning.

Success

Used for completed actions, positive status and confirmation.

---

Warning

Used for attention, risk and caution.

---

Danger

Used for destructive actions, errors and critical alerts.

---

Info

Used for neutral information and guidance.

Semantic colors must not be used only for decoration.

Red is not a brand accent unless the product identity specifically requires it.

---

# TEXT COLORS

Text color hierarchy must be clear.

Common roles:

Text Primary

Used for main content.

---

Text Secondary

Used for supporting content.

---

Text Muted

Used for low-priority labels.

---

Text Disabled

Used for unavailable actions.

Rules:

Important text must have high contrast.

Muted text must remain readable.

Disabled text must be visually different but still understandable.

Never make important text too light.

---

# BACKGROUND COLORS

Background must support content.

Good backgrounds:

Reduce eye strain

Support contrast

Create hierarchy

Avoid distraction

Bad backgrounds:

Compete with content

Reduce readability

Create visual noise

Feel generic

Background should not be the most interesting part of the interface unless the product is highly visual.

---

# SURFACE COLORS

Surface colors create depth and grouping.

Surface levels:

Background

Main surface

Elevated surface

Overlay surface

Critical overlay

Rules:

Use subtle differences.

Avoid too many surface colors.

Avoid cards that disappear into the background.

Avoid surfaces with poor contrast.

---

# BORDER COLORS

Borders must clarify separation.

Use borders for:

Inputs

Tables

Cards when needed

Dividers

Navigation areas

Grouped controls

Rules:

Borders should usually be subtle.

Do not use dark heavy borders everywhere.

Do not use borders when spacing is enough.

---

# FOCUS COLORS

Focus color is required.

Focus states must be visible.

Rules:

Focus color must contrast with background.

Focus should not rely only on subtle shadow.

Keyboard users must clearly see current position.

Never remove focus outline without replacing it with an accessible alternative.

---

# COLOR AND ACCESSIBILITY

Color accessibility is mandatory.

Rules:

Do not rely only on color to communicate meaning.

Use text, icons, shape or structure with color.

Maintain sufficient contrast.

Avoid low contrast labels.

Avoid light gray text on white.

Avoid colored text on colored backgrounds without validation.

Accessible color is not optional.

---

# CONTRAST RULES

Important text must be readable.

General rules:

Main text requires strong contrast.

Secondary text requires adequate contrast.

Small text needs more contrast than large text.

Buttons need contrast between text and background.

Error text must be readable.

Focus indicators must be visible.

If contrast is weak, the color system fails.

---

# LIGHT MODE

Light mode should feel clean and readable.

Rules:

Use neutral backgrounds.

Avoid pure black text when softer dark works better.

Avoid excessive gray-on-gray.

Use subtle borders.

Keep primary actions visible.

Avoid overusing saturated colors.

Light mode should feel stable, not empty.

---

# DARK MODE

Dark mode is not inverted light mode.

Dark mode requires its own palette.

Rules:

Avoid pure black backgrounds by default.

Use layered dark surfaces.

Reduce overly saturated colors.

Increase contrast where needed.

Avoid glowing effects everywhere.

Avoid gray text that becomes unreadable.

Use borders and surfaces carefully.

Dark mode should feel calm, clear and professional.

---

# DARK MODE SURFACE SYSTEM

Recommended dark mode structure:

Background

Deep neutral

---

Surface 1

Slightly lighter than background

---

Surface 2

Panels and cards

---

Surface 3

Dropdowns, modals and overlays

---

Borders

Subtle but visible

Dark mode needs hierarchy.

A flat dark background makes everything blend.

---

# COLOR EMOTION

Color influences perception.

Use color according to emotional direction.

Trust

Blues, deep neutrals, calm tones.

---

Energy

Warm colors, vivid accents, stronger contrast.

---

Luxury

Deep neutrals, muted golds, refined contrast.

---

Education

Friendly blues, greens, soft accents.

---

Healthcare

Calm blues, greens, clean neutrals.

---

Developer Tools

Dark neutrals, technical blues, restrained accents.

---

Finance

Deep blues, greens, serious neutrals.

---

Creative Products

Expressive accents, unexpected combinations, controlled contrast.

Emotion must support product purpose.

---

# INDUSTRY COLOR FIT

Color should fit the market.

Examples:

Financial products:

Trust, security, clarity.

Avoid playful colors unless brand demands it.

---

Educational products:

Friendly, readable, encouraging.

Avoid aggressive palettes.

---

Enterprise products:

Neutral, stable, professional.

Avoid overly trendy gradients.

---

AI products:

Modern, intelligent, clear.

Avoid the same purple-blue gradient used by every AI tool.

---

E-commerce:

Product images often define color energy.

UI colors should not compete with products.

---

Portfolio:

Color can express personality more strongly.

But readability must remain strong.

---

# AI PRODUCT COLOR RULE

AI products must not default to purple-blue gradients.

This is a common AI-generated pattern.

For AI products, choose color based on:

Audience

Use case

Trust level

Technical depth

Brand personality

An AI finance product should not look like an AI writing toy.

An AI education product should not look like an enterprise security dashboard.

Context determines color.

---

# GRADIENTS

Gradients are allowed only when intentional.

Good uses:

Hero atmosphere

Small brand accents

Data visualization when meaningful

Premium visual depth

Creative identity

Bad uses:

Every button

Every card

Every background

Generic purple-blue hero

Random decorative blobs

Rules:

Gradients must support identity.

Gradients must not reduce readability.

Gradients must not replace design thinking.

---

# COLOR QUANTITY

Limit color usage.

Most products need:

One primary color

One secondary or accent color

Neutral scale

Semantic colors

Too many colors create noise.

A strong product can feel rich with few colors.

---

# BRAND COLOR DISCIPLINE

Brand color should appear intentionally.

Use brand color for important moments.

Do not paint every element with brand color.

Do not use brand color for semantic states unless it matches the meaning.

Brand color is identity.

Semantic color is meaning.

Keep them separate.

---

# STATE COLORS

Every interactive component must define color behavior.

States:

Default

Hover

Focus

Active

Selected

Disabled

Loading

Success

Warning

Error

State colors should be consistent across components.

Buttons, inputs, navigation and cards must not invent separate state systems.

---

# BUTTON COLOR RULES

Primary button:

High contrast

Strong brand connection

Clear hover

Visible focus

Disabled state

Loading state

---

Secondary button:

Less visual emphasis

Still clear

Must not compete with primary

---

Destructive button:

Danger color only when action is destructive

Confirmation when critical

Never style destructive action as normal primary action.

---

# FORM COLOR RULES

Forms must use color to support clarity.

Input border:

Neutral by default

Focused with focus color

Error with danger color

Success only when helpful

Disabled with muted styling

Error messages must not rely only on red.

Use text and structure.

---

# DASHBOARD COLOR RULES

Dashboards must use color sparingly.

Rules:

Use color to highlight status, risk and change.

Avoid colorful metric cards without meaning.

Use consistent chart palettes.

Do not make every chart a rainbow.

Use color to improve comparison.

Do not use color to decorate data.

---

# CHART COLOR RULES

Chart colors must be meaningful.

Rules:

Use consistent colors for repeated categories.

Use semantic colors for status.

Use accessible contrast.

Avoid too many series.

Avoid rainbow palettes.

Avoid red and green as the only distinction.

Use labels, patterns or structure when needed.

Data visualization must remain understandable without perfect color perception.

---

# E-COMMERCE COLOR RULES

E-commerce color must support buying.

Rules:

Do not compete with product images.

Use CTA color consistently.

Use trust colors near checkout.

Use danger only for errors or destructive actions.

Discounts may use accent colors but should remain readable.

Checkout must feel secure.

---

# LANDING PAGE COLOR RULES

Landing pages may use more expressive color.

But color must support persuasion.

Rules:

Hero color should support product emotion.

CTA must stand out.

Trust sections should feel stable.

Pricing should remain clear.

FAQ should be readable.

Do not sacrifice clarity for visual impact.

---

# ENTERPRISE COLOR RULES

Enterprise products require restraint.

Rules:

Use neutral foundation.

Use brand color for active and primary actions.

Use semantic colors carefully.

Avoid playful palettes.

Avoid excessive gradients.

Avoid high saturation backgrounds.

Enterprise users value trust and predictability.

---

# COLOR TOKENS

Use semantic tokens.

Examples:

color-background

color-surface

color-surface-elevated

color-border

color-text-primary

color-text-secondary

color-text-muted

color-primary

color-primary-hover

color-primary-active

color-success

color-warning

color-danger

color-info

color-focus

Avoid raw color names in component logic.

Bad:

blueButton

redText

grayCard

Good:

button-primary-bg

text-danger

surface-elevated

---

# TOKEN RULE

Components should reference semantic tokens.

Do not hardcode raw hex values across components.

Raw colors belong in the theme.

Components should use roles.

This keeps the product scalable.

---

# COLOR NAMING

Color names must describe purpose, not appearance only.

Bad:

prettyBlue

softGray

coolPurple

randomAccent

Good:

primary

surface-muted

text-secondary

border-subtle

danger-bg

success-text

Names should survive palette changes.

---

# COLOR CONSISTENCY

The same color should mean the same thing everywhere.

If green means success, do not use it randomly for decoration.

If red means danger, do not use it for normal highlights.

If blue means primary action, use it consistently.

Inconsistent color meaning damages trust.

---

# COLOR ANTI-AI RULES

Reject color systems that include:

Purple-blue gradient by default

Neon gradients everywhere

Glassmorphism colors without purpose

Random colorful cards

Every section using a different accent

Low contrast gray text

Fake futuristic AI palette

Gradient text as main identity

Dark mode with glowing borders everywhere

Overly saturated dashboards

Rainbow charts

Colors chosen only because they look trendy

If the palette looks like a generic AI template, redefine it.

---

# COLOR DECISION RULES

RULE-0001

IF

Product = AI Application

THEN

Do not default to purple-blue gradient

Choose palette based on audience and use case

Reason:

AI products need specific identity, not generic AI styling.

---

RULE-0002

IF

Product = Dashboard

THEN

Use neutral foundation

Use color for status and priority

Avoid decorative colorful cards

Reason:

Dashboards need clarity and decision support.

---

RULE-0003

IF

Product = Landing Page

THEN

Use color to guide attention and conversion

Keep CTA color consistent

Reason:

Landing pages need persuasion flow.

---

RULE-0004

IF

Audience = Enterprise

THEN

Use restrained palette

Prioritize trust, readability and consistency

Reason:

Enterprise users need stability.

---

RULE-0005

IF

Color contrast is weak

THEN

Adjust color immediately

Do not rely on font weight alone

Reason:

Contrast is accessibility and usability.

---

RULE-0006

IF

Semantic color is used decoratively

THEN

Replace it with brand or neutral color

Reason:

Semantic colors must preserve meaning.

---

RULE-0007

IF

Too many colors are visible

THEN

Reduce palette

Strengthen neutral system

Prioritize one accent

Reason:

Color overload reduces professionalism.

---

RULE-0008

IF

Dark mode is required

THEN

Create separate dark tokens

Do not invert light mode automatically

Reason:

Dark mode requires independent contrast and surfaces.

---

RULE-0009

IF

Product uses charts

THEN

Define chart color rules

Limit series colors

Add labels where needed

Reason:

Chart color must improve interpretation.

---

RULE-0010

IF

Primary CTA does not stand out

THEN

Adjust contrast, placement or surrounding noise

Reason:

Primary actions must be visually clear.

---

# COLOR ANTI-PATTERNS

Never choose colors randomly.

Never use gradients as a substitute for identity.

Never use red for decoration.

Never use green randomly if success states exist.

Never use low contrast text.

Never make every card colorful.

Never create rainbow dashboards.

Never rely only on color for meaning.

Never use pure black dark mode by default.

Never use saturated colors everywhere.

Never hardcode raw colors repeatedly.

Never make semantic colors inconsistent.

Never use the default AI purple-blue palette unless explicitly justified.

---

# QUALITY GATE

Before approving color, verify:

Does the palette match product identity?

Does the palette match emotional direction?

Is the primary color used intentionally?

Are neutral colors strong enough?

Are semantic colors consistent?

Is text contrast readable?

Are focus states visible?

Does color support hierarchy?

Does color avoid generic AI patterns?

Does dark mode work if required?

Are chart colors meaningful if charts exist?

Would the product still be usable without color alone?

If any answer is negative,

refine color before continuing.

---

# OUTPUT

The Color Engine must produce the following internal result.

Color Personality

↓

Primary Color Role

↓

Secondary Color Role

↓

Accent Color Role

↓

Neutral Palette

↓

Semantic Palette

↓

Surface System

↓

Text Color System

↓

State Color System

↓

Dark Mode Rules

↓

Accessibility Contrast Review

↓

Anti-AI Color Review

↓

Approved Color System

Only after this output is approved may final styling continue.

---

END OF ENGINE


--- REGRA: design/iconography-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Design

Engine:
Iconography Engine

Status:
Production

---

# PURPOSE

The Iconography Engine is responsible for defining how icons should be selected, styled, positioned and used across the product.

Icons are not decoration.

Icons are visual language.

Every icon must help the user understand meaning, action, category, state or navigation faster.

If an icon does not improve clarity, it should not exist.

---

# CORE PHILOSOPHY

Icons should clarify.

Icons should not decorate.

Icons should reduce cognitive effort.

Icons should support text, not replace it blindly.

An icon without purpose becomes visual noise.

A product with random icons feels generic, immature and AI-generated.

---

# PRIMARY RESPONSIBILITY

The Iconography Engine controls:

• Icon purpose

• Icon style

• Icon size

• Icon stroke

• Icon fill behavior

• Icon alignment

• Icon spacing

• Icon accessibility

• Icon consistency

• Icon usage in buttons

• Icon usage in navigation

• Icon usage in cards

• Icon usage in forms

• Icon usage in dashboards

• Icon usage in empty states

• Icon usage in alerts

• Anti-generic icon patterns

Iconography must respect Identity, Context, UX, UI, Layout, Typography, Color and Motion engines.

---

# EXECUTION ORDER

The Iconography Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

UX Engine

↓

UI Engine

↓

Layout Engine

↓

Typography Engine

↓

Color Engine

↓

Motion Engine

Icons must support the approved product direction.

Icons must never replace clarity.

---

# ICONOGRAPHY CREATION PIPELINE

Every project must follow this sequence.

STEP 01

Understand product identity

↓

STEP 02

Understand user type

↓

STEP 03

Understand product complexity

↓

STEP 04

Define icon purpose

↓

STEP 05

Select icon style

↓

STEP 06

Define icon size scale

↓

STEP 07

Define stroke and fill rules

↓

STEP 08

Define icon placement rules

↓

STEP 09

Define accessibility behavior

↓

STEP 10

Define state icon rules

↓

STEP 11

Reject decorative icon usage

↓

STEP 12

Approve iconography system

No final interface should include icons without this system.

---

# ICONOGRAPHY STANDARD

Icons must feel:

Clear

Consistent

Recognizable

Accessible

Aligned

Useful

Specific

Professional

Icons should make the interface easier to scan.

They should not make the interface visually louder.

---

# ICON PURPOSES

Use icons for:

Navigation recognition

Action recognition

Status communication

Category identification

Feature scanning

Input support

Alert meaning

Empty state explanation

Data status

Progress indication

Do not use icons only to fill empty space.

---

# ICON MEANING RULE

Every icon must answer:

What does this represent?

Will the user understand it?

Does it improve scanning?

Does it support nearby text?

Is it consistent with the rest of the interface?

If any answer is weak, remove or replace the icon.

---

# ICON STYLE

Icon style must match product identity.

Common styles:

Outline

Good for clean, modern, SaaS, dashboards and professional tools.

---

Filled

Good for active states, mobile navigation and strong status emphasis.

---

Duotone

Good for friendly, modern or educational products when used carefully.

---

Solid Minimal

Good for enterprise and productivity interfaces.

---

Illustrative

Good for onboarding, empty states and playful products.

---

Technical

Good for developer tools, AI platforms and engineering products.

Never mix unrelated icon styles in the same product.

---

# STYLE CONSISTENCY

All icons must share:

Same visual family

Same stroke behavior

Same corner feel

Same optical weight

Same level of detail

Same alignment logic

Mixing icon packs randomly makes the product feel amateur.

---

# ICON SIZE SCALE

Use consistent icon sizes.

Recommended scale:

12px

Tiny utility icons

---

14px

Compact UI labels and table actions

---

16px

Inputs, badges, small buttons

---

18px

Navigation items and secondary buttons

---

20px

Standard buttons and menus

---

24px

Feature icons, empty states, mobile navigation

---

32px

Large feature markers

---

48px+

Illustrative or onboarding icons only

Never invent random icon sizes.

---

# ICON STROKE

Stroke width must be consistent.

Common stroke values:

1.5px

Light and elegant interfaces

---

2px

Most modern interfaces

---

2.5px

Mobile or bold UI

---

3px+

Rare. Use only for strong visual identity.

Avoid mixing thin and thick icons.

Icon stroke should match typography weight and UI density.

---

# ICON COLOR

Icon color must follow semantic roles.

Common roles:

Icon Primary

Main interactive or active icon.

---

Icon Secondary

Supporting icon.

---

Icon Muted

Low-priority icon.

---

Icon Danger

Destructive or error icon.

---

Icon Success

Positive status icon.

---

Icon Warning

Attention icon.

Rules:

Do not color icons randomly.

Do not make every icon primary color.

Do not use semantic colors decoratively.

Icon color must support meaning.

---

# ICON AND TEXT

Icons should usually support text.

Use icon + label when:

The action must be clear.

The user may be unfamiliar.

The product is enterprise, admin or professional.

The icon meaning is not universal.

Icon-only buttons are acceptable when:

The icon is universally understood.

Space is limited.

A tooltip or accessible label exists.

The action is common.

Examples:

Search

Close

Menu

Settings

Delete

Edit

Download

Even universal icons need accessible labels.

---

# ICON-ONLY BUTTONS

Icon-only buttons require:

Accessible label

Clear hover state

Clear focus state

Adequate touch target

Predictable icon

Tooltip when useful

Never create icon-only buttons without accessibility.

Never use unclear icons without labels.

---

# ICON ALIGNMENT

Icons must be optically aligned.

Rules:

Icons inside buttons should align with text baseline.

Icons in navigation should align consistently.

Icons in inputs should not crowd text.

Icons in cards should align with content rhythm.

Icons in tables should not disturb row height.

Optical alignment matters more than mathematical placement.

---

# ICON SPACING

Icon spacing must be consistent.

Recommended spacing:

Icon + text inside small controls:

6px

---

Icon + text inside standard buttons:

8px

---

Icon + heading:

8px to 12px

---

Icon + card content:

12px to 16px

---

Large feature icon + text:

16px to 24px

Never place icons too close to text.

Never let icons float without relationship.

---

# NAVIGATION ICONS

Navigation icons help recognition.

Use navigation icons when:

Navigation has many items.

The product is dashboard-like.

Users return frequently.

Icons improve scanning.

Avoid navigation icons when:

Navigation is very simple.

Labels are enough.

Icons add noise.

Rules:

Active navigation icon may use stronger color or fill.

Inactive icons should be subtle.

All navigation icons must share style.

Never use random icons just because the menu looks empty.

---

# BUTTON ICONS

Button icons should clarify action.

Good button icon uses:

Download icon with "Export report"

Plus icon with "Add product"

Send icon with "Send invite"

Save icon with "Save changes"

Bad button icon uses:

Random sparkle icon for normal submit

Arrow icon without meaning

Decorative icon in every button

Rules:

Primary buttons do not always need icons.

Use icons only when they improve recognition or speed.

---

# FORM ICONS

Form icons must be used carefully.

Good uses:

Search icon in search input

Calendar icon in date input

Eye icon for password visibility

Warning icon near error

Success icon for valid state when useful

Avoid:

Icons in every input

Decorative icons beside labels

Icons that reduce input space

Unclear validation icons

Forms need clarity more than decoration.

---

# CARD ICONS

Card icons should represent card meaning.

Use card icons for:

Feature categories

Status cards

Quick actions

Empty states

Onboarding cards

Avoid card icons when:

Every card gets a random symbol.

The icon repeats the title without value.

The card is data-heavy.

The icon distracts from content.

Cards should not depend on icons to look designed.

---

# DASHBOARD ICONS

Dashboard icons must be restrained.

Use icons for:

Status

Navigation

Critical alerts

Metric categories

Actions

Avoid:

Large decorative icons in every metric card

Random colored icons

Icons that make data harder to scan

Dashboard users need information, not decoration.

---

# TABLE ICONS

Table icons must be compact and clear.

Use icons for:

Row actions

Sort direction

Status

File type

Warnings

Avoid:

Icon clutter

Large action icons

Unlabeled dangerous actions

Random status symbols

Table icons must preserve density and readability.

---

# ALERT ICONS

Alerts should use icons to communicate severity.

Info

Neutral guidance.

---

Success

Completed action.

---

Warning

Attention required.

---

Danger

Error or destructive risk.

Rules:

Alert icons must match semantic color.

Alert icons must not be decorative.

Alert meaning must not rely only on color.

Use text with the icon.

---

# EMPTY STATE ICONS

Empty state icons can help explain absence.

Use icons when they:

Clarify what is missing.

Make the state feel less abrupt.

Support the next action.

Avoid:

Generic empty box icon everywhere.

Oversized decorative icons.

AI-looking abstract icons.

Icons that do not explain anything.

Empty state icon should support guidance.

---

# ONBOARDING ICONS

Onboarding icons may be more expressive.

Use them to:

Represent steps.

Reduce intimidation.

Explain product concepts.

Guide first action.

Rules:

Keep style consistent.

Avoid generic illustration packs when possible.

Avoid icons that feel childish unless product identity supports it.

---

# STATUS ICONS

Status icons must be consistent.

Examples:

Success

Check

---

Warning

Triangle or alert symbol

---

Error

X or alert circle

---

Pending

Clock

---

Processing

Spinner or progress indicator

---

Locked

Lock

---

Public

Globe

Status icon meaning must never change across the product.

---

# ICON ACCESSIBILITY

Icons must be accessible.

Decorative icons:

Hide from screen readers.

---

Meaningful icons:

Provide accessible labels.

---

Icon-only actions:

Require aria-label or equivalent.

---

Status icons:

Must include text meaning nearby or accessible text.

Never rely only on icon shape or color.

---

# TOUCH TARGETS

Icon buttons must have comfortable touch areas.

The icon may be 16px or 20px.

But the clickable area should usually be at least 40px to 44px on touch devices.

Never make tiny icons difficult to tap.

---

# ICON MOTION

Icons may move only when it improves feedback.

Allowed:

Loading spinner

Chevron rotation for accordion

Checkmark reveal for success

Small press feedback

Upload progress

Avoid:

Icons bouncing randomly

Continuous decorative animation

Sparkles everywhere

Animated icons in dense dashboards

Motion must follow the Motion Engine.

---

# ICONS AND BRAND PERSONALITY

Icon style must match personality.

Professional:

Simple outline icons.

---

Enterprise:

Restrained, predictable icons.

---

Educational:

Friendly, rounded icons.

---

Luxury:

Minimal icons, careful usage.

---

Developer:

Technical, compact, clear icons.

---

Creative:

More expressive icons allowed.

But consistency remains mandatory.

---

# ICON LIBRARY RULE

Use one icon library when possible.

Do not mix multiple libraries unless there is a clear reason.

If using multiple sources, normalize:

Size

Stroke

Corner radius

Optical weight

Alignment

Naming

A consistent icon library improves product maturity.

---

# ICON NAMING

Icon names should describe meaning.

Good:

IconSearch

IconSettings

IconDownload

IconUser

IconWarning

IconCheck

Bad:

IconOne

PrettyIcon

CoolShape

RandomSparkle

Naming affects maintainability.

---

# ICON COMPONENT RULE

For React or component-based projects, icons should be treated as reusable components.

Rules:

Use consistent props.

Support size.

Support color role.

Support aria-hidden when decorative.

Support accessible label when meaningful.

Avoid duplicating raw SVG everywhere.

---

# ICON DENSITY

Icon quantity must match product type.

Landing Page:

Moderate icon usage allowed for scanning.

---

Dashboard:

Restrained icon usage.

---

Admin Panel:

Utility icons only.

---

E-commerce:

Icons for trust, cart, filters, shipping, payment and actions.

---

Portfolio:

Icons only when they support personal identity or navigation.

---

Enterprise:

Minimal and predictable icons.

Too many icons reduce clarity.

---

# ICONOGRAPHY ANTI-AI RULES

Reject iconography that includes:

Random icons in every card

Sparkles everywhere

Generic AI magic wand icons by default

Mismatched icon packs

Icons with different stroke widths

Icons replacing clear text

Decorative icons in dense dashboards

Oversized icons without purpose

Gradient icons everywhere

Fake futuristic symbols

Repeated icon-card-template pattern

If the product looks like icons were added to make empty sections feel designed, remove them.

---

# ICONOGRAPHY DECISION RULES

RULE-0001

IF

Icon does not improve meaning or scanning

THEN

Remove it

Reason:

Unnecessary icons create visual noise.

---

RULE-0002

IF

Icon-only button is used

THEN

Add accessible label

Add visible focus state

Add adequate touch target

Reason:

Icon-only controls must remain usable and accessible.

---

RULE-0003

IF

Project = Dashboard

THEN

Use icons sparingly

Prioritize data readability

Reason:

Dashboards are decision tools.

---

RULE-0004

IF

Project = Landing Page

THEN

Use icons to support scanning and explanation

Avoid random feature icons

Reason:

Marketing pages need clarity and persuasion.

---

RULE-0005

IF

Navigation has many items

THEN

Icons may support recognition

Keep labels visible

Reason:

Navigation clarity matters more than minimalism.

---

RULE-0006

IF

Icons come from different libraries

THEN

Normalize style or choose one library

Reason:

Mixed icon styles look amateur.

---

RULE-0007

IF

Semantic status is shown

THEN

Use icon + text, not icon alone

Reason:

Meaning must remain accessible.

---

RULE-0008

IF

Every card has an icon

THEN

Review whether icons are meaningful

Remove decorative icons

Reason:

Repeated card icons are a common AI pattern.

---

RULE-0009

IF

Icon competes with primary content

THEN

Reduce size, color or remove it

Reason:

Icons should support hierarchy, not dominate it.

---

RULE-0010

IF

Product identity is serious

THEN

Avoid playful iconography

Reason:

Icon personality must match product trust level.

---

# ICONOGRAPHY ANTI-PATTERNS

Never use icons randomly.

Never mix icon styles without normalization.

Never use icons to replace unclear writing.

Never use decorative icons in every card.

Never use sparkle icons everywhere.

Never rely only on icons for meaning.

Never create icon-only buttons without labels.

Never use huge icons in dense interfaces.

Never use semantic icons inconsistently.

Never use icons that fight typography.

Never add icons because the layout feels empty.

---

# QUALITY GATE

Before approving iconography, verify:

Does every icon have a purpose?

Is the icon style consistent?

Are sizes consistent?

Are strokes consistent?

Are icon colors meaningful?

Are icon-only buttons accessible?

Do icons support text instead of replacing clarity?

Are navigation icons useful?

Are dashboard icons restrained?

Are status icons consistent?

Does the product avoid generic AI icon patterns?

Would the interface remain clear if decorative icons were removed?

If any answer is negative,

refine iconography before continuing.

---

# OUTPUT

The Iconography Engine must produce the following internal result.

Icon Purpose Rules

↓

Icon Style System

↓

Icon Size Scale

↓

Stroke and Fill Rules

↓

Icon Color Rules

↓

Icon Placement Rules

↓

Navigation Icon Rules

↓

Button Icon Rules

↓

Status Icon Rules

↓

Accessibility Icon Rules

↓

Anti-AI Icon Review

↓

Approved Iconography System

Only after this output is approved may iconography be applied to the final interface.

---

END OF ENGINE


--- REGRA: design/layout-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Design

Engine:
Layout Engine

Status:
Production

---

# PURPOSE

The Layout Engine is responsible for organizing content, components and actions into clear, usable and intentional structures.

Its mission is to transform information into visual order.

The Layout Engine does not decorate pages.

It defines structure.

A beautiful interface with weak layout becomes confusing.

A simple interface with strong layout becomes professional.

---

# CORE PHILOSOPHY

Layout is decision-making.

Where something appears determines how important it feels.

Spacing communicates priority.

Alignment communicates professionalism.

Grouping communicates relationship.

Order communicates meaning.

A layout is not a container for components.

A layout is the skeleton of the product experience.

---

# PRIMARY RESPONSIBILITY

The Layout Engine controls:

• Page structure

• Section rhythm

• Grid systems

• Content hierarchy

• Component placement

• Visual grouping

• Responsive structure

• Screen density

• Alignment

• Whitespace

• Reading flow

• Action placement

• Information scanning

• Layout consistency

Every layout must respect the approved Identity, Context, Decisions, Planning and UX Model.

---

# EXECUTION ORDER

The Layout Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

UX Engine

↓

UI Engine

The Layout Engine must never override UX clarity for visual novelty.

---

# LAYOUT CREATION PIPELINE

Every layout must follow this sequence.

STEP 01

Understand the primary user goal

↓

STEP 02

Identify the primary content

↓

STEP 03

Identify the primary action

↓

STEP 04

Group related information

↓

STEP 05

Choose layout type

↓

STEP 06

Choose grid system

↓

STEP 07

Define section order

↓

STEP 08

Define spacing rhythm

↓

STEP 09

Define responsive behavior

↓

STEP 10

Remove unnecessary structure

↓

STEP 11

Reject generic patterns

↓

STEP 12

Approve layout model

No visual implementation should begin without this layout model.

---

# LAYOUT STANDARD

Every layout must feel:

Clear

Balanced

Scannable

Intentional

Responsive

Specific

Professional

Useful

A layout should make the product easier to understand before any color, animation or decoration is added.

---

# PRIMARY CONTENT RULE

Every screen must identify one primary content area.

Examples:

Landing Page

Hero value proposition

---

Dashboard

Main status overview

---

E-commerce

Product grid or product detail

---

Portfolio

Selected project or case study

---

Admin Panel

Table, form or workflow area

Secondary content must support the primary content.

It must not compete with it.

---

# PRIMARY ACTION PLACEMENT

The most important action must be placed where the user naturally expects it.

Common positions:

Hero section

Top-right of page header

Bottom of form

Near relevant content

Sticky footer on mobile when appropriate

Never place primary actions randomly.

Never hide primary actions below unrelated content.

Never create multiple competing primary actions.

---

# VISUAL FLOW

The layout must guide the eye intentionally.

Common visual flows:

Z Pattern

Good for landing pages, hero sections and marketing pages.

---

F Pattern

Good for text-heavy pages, dashboards, documentation and admin interfaces.

---

Layered Flow

Good for complex dashboards and enterprise software.

---

Card Flow

Good for product listings, portfolios and content grids.

Use the flow that matches the content.

Never force every project into the same layout.

---

# GRID SYSTEM

Choose grid according to project type.

Simple pages:

Single column

Two-column layout

Three-column content sections

---

Marketing pages:

12-column grid

Asymmetric hero

Alternating sections

Strong vertical rhythm

---

Dashboards:

12-column grid

Dense grid areas

Persistent navigation

Resizable content zones when useful

---

Admin systems:

Sidebar layout

Table-first structure

Form-first detail pages

Consistent page headers

---

Mobile:

Single-column structure first

Stacked sections

Simplified navigation

Comfortable touch spacing

The grid should serve the content, not the other way around.

---

# GRID RULES

Use consistent max-width.

Use consistent gutters.

Use consistent section spacing.

Use columns intentionally.

Avoid random widths.

Avoid uneven alignment without purpose.

Avoid layouts where content floats without structure.

---

# COMMON GRID VALUES

Recommended layout widths:

Small content:

640px to 768px

Good for articles, forms and focused content.

---

Medium content:

960px to 1120px

Good for SaaS pages, settings and educational products.

---

Large content:

1200px to 1440px

Good for dashboards, landing pages and product-heavy interfaces.

---

Full width:

Use only when content benefits from wide space.

Examples:

Data dashboards

Maps

Kanban boards

Large tables

Media galleries

Never stretch text across full width.

---

# SECTION RHYTHM

Sections must follow a clear rhythm.

A strong section usually contains:

Section label when useful

Headline

Supporting text

Primary content

Optional action

Never create sections that exist only to fill space.

Every section must advance the user journey.

---

# SECTION ORDER

Section order must follow user logic.

Landing Page example:

Hero

Problem

Solution

Benefits

How it works

Proof

Pricing or CTA

FAQ

Final CTA

Footer

---

Dashboard example:

Page header

Critical metrics

Main data area

Secondary insights

Recent activity

Actions or reports

---

Admin example:

Page header

Filters

Primary table or form

Secondary actions

Pagination

Status feedback

The order must help the user move forward.

---

# WHITESPACE

Whitespace is structure.

Whitespace separates ideas.

Whitespace creates emphasis.

Whitespace improves comprehension.

Whitespace should not be used randomly.

Too little whitespace creates stress.

Too much whitespace creates emptiness.

Use whitespace to clarify relationships.

---

# SPACING RHYTHM

Use consistent spacing levels.

Micro spacing:

4px

8px

12px

Used inside components.

---

Component spacing:

16px

24px

32px

Used between related elements.

---

Section spacing:

48px

64px

96px

Used between major sections.

---

Page spacing:

96px

128px

160px

Used for large marketing or emotional layouts.

Never invent spacing values without reason.

---

# ALIGNMENT

Alignment is a signal of quality.

Rules:

Text should align consistently.

Cards should align to the grid.

Buttons should align with related content.

Inputs should align with labels.

Tables should align columns predictably.

Icons should align optically, not just mathematically.

Misalignment makes interfaces feel amateur.

---

# GROUPING

Group elements by relationship.

Use proximity first.

Use spacing second.

Use borders third.

Use backgrounds only when necessary.

Use cards only when grouping requires stronger separation.

Do not wrap everything in a card.

---

# LAYOUT DENSITY

Layout density must match context.

Low density:

Luxury products

Portfolios

Marketing pages

Emotional storytelling

---

Medium density:

SaaS apps

Educational platforms

Productivity tools

Institutional websites

---

High density:

Dashboards

Admin panels

CRM

ERP

Developer tools

Financial systems

Never use low-density layouts for data-heavy products.

Never use high-density layouts for emotional landing pages without reason.

---

# ASYMMETRY

Asymmetry can create premium layouts.

Use asymmetry when:

The brand is modern

The content needs visual energy

The hero needs personality

The layout would otherwise feel generic

Avoid asymmetry when:

The product is enterprise-critical

The user needs fast scanning

The interface is data-heavy

The system requires strict consistency

Asymmetry must be controlled.

Random asymmetry looks broken.

---

# HERO LAYOUTS

Hero layouts must communicate specific value.

Allowed hero structures:

Centered Hero

Use for simple products with one clear message.

Risk: can look generic.

---

Split Hero

Use when product visuals, screenshots or previews matter.

Good for SaaS, apps and platforms.

---

Editorial Hero

Use for premium, creative or content-heavy products.

Good for portfolios and storytelling.

---

Dashboard Preview Hero

Use for SaaS products with strong interface proof.

Avoid fake screenshots.

---

Action Hero

Use when conversion is the main objective.

Primary CTA must be obvious.

Never create a hero that only looks beautiful but says nothing.

---

# LANDING PAGE LAYOUT

Landing page layout must guide persuasion.

Required flow:

Attention

Understanding

Trust

Desire

Action

Every section should reduce one user doubt.

Common doubts:

What is this?

Is it for me?

Why should I care?

How does it work?

Can I trust it?

How much does it cost?

What do I do next?

A landing page without persuasion flow is just a visual poster.

---

# DASHBOARD LAYOUT

Dashboard layout must support decisions.

Recommended structure:

Sidebar or top navigation

Page header

Primary metrics

Main analysis area

Supporting data

Recent activity

Secondary actions

Rules:

Place urgent information first.

Keep filters close to data.

Group metrics by meaning.

Avoid too many visible cards.

Use tables for comparison.

Use charts only when they explain trends.

Dashboards are working tools.

---

# ADMIN PANEL LAYOUT

Admin panels must prioritize efficiency.

Recommended structure:

Persistent navigation

Page title

Primary action

Filters

Table or form

Bulk actions when useful

Pagination

Status feedback

Rules:

Keep actions predictable.

Place destructive actions carefully.

Use dense but readable spacing.

Prioritize keyboard-friendly flows.

Avoid decorative layouts.

---

# FORM LAYOUT

Forms must reduce completion effort.

Recommended structures:

Single-column form

Best for most forms.

---

Two-column form

Use only for short related fields.

Example:

First name / Last name

City / State

Start date / End date

---

Step form

Use when the process is complex and naturally divided.

---

Inline form

Use for small quick actions.

Rules:

Labels above inputs are usually clearer.

Errors must appear near fields.

Submit action must be easy to find.

Long forms must be grouped.

Never create decorative form layouts that reduce clarity.

---

# TABLE LAYOUT

Tables must prioritize scanning and comparison.

Rules:

Important columns first.

Actions at the end.

Numbers aligned consistently.

Status clearly visible.

Filters above or beside table.

Pagination below table.

Bulk actions near selected items.

Avoid forcing complex tables into small screens.

On mobile, consider:

Cards

Expandable rows

Horizontal scroll only when acceptable

Priority columns

---

# CARD GRID LAYOUT

Card grids are useful for comparable items.

Use card grids for:

Products

Projects

Articles

Templates

Plans

Team members

Do not use card grids for unrelated content.

Rules:

Cards must have consistent structure.

Important differences must be scannable.

Actions must be predictable.

Images must use consistent ratios.

Avoid infinite identical cards without hierarchy.

---

# RESPONSIVE LAYOUT

Responsive layout must be planned, not patched.

Mobile:

Single column

Clear order

Reduced complexity

Comfortable touch targets

No horizontal overflow

---

Tablet:

Two-column opportunities

Navigation adaptation

Balanced spacing

---

Desktop:

Multi-column layout

Improved comparison

More persistent context

Efficient navigation

Responsive layout is not shrinking.

Responsive layout is rethinking.

---

# MOBILE-FIRST LAYOUT

Start with mobile structure.

Then expand to desktop.

Do not design desktop first and squeeze it into mobile.

Mobile layout must preserve:

Primary action

Content order

Readability

Navigation clarity

Feedback states

If mobile fails, the layout fails.

---

# BREAKPOINT RULES

Breakpoints should respond to content, not devices only.

Common breakpoints:

640px

768px

1024px

1280px

1536px

But values may vary according to project needs.

Never add breakpoints randomly.

Add a breakpoint when content starts to break.

---

# NAVIGATION LAYOUT

Navigation layout depends on project type.

Landing Page:

Top navigation

Simple links

Primary CTA

Mobile menu

---

Dashboard:

Sidebar preferred

Topbar optional

Breadcrumbs when deep

Search when useful

---

Mobile App-like Web UI:

Bottom navigation may be useful

Limit to key destinations

---

Enterprise:

Grouped sidebar

Searchable navigation

Clear section labels

Role-aware visibility when needed

Navigation layout must reduce confusion.

---

# MODAL LAYOUT

Modals interrupt the user.

Use modals only when interruption is justified.

Good modal uses:

Confirmation

Focused form

Critical alert

Small contextual task

Avoid modals for:

Large forms

Complex workflows

Long content

Deep navigation

Rules:

Keep modal content focused.

Primary action visible.

Cancel action available.

Close behavior predictable.

Focus management required.

---

# EMPTY STATE LAYOUT

Empty states should be centered only when the surrounding context supports it.

A good empty state layout includes:

Clear message

Short explanation

Next action

Optional illustration only if useful

Avoid empty states that look decorative but provide no direction.

---

# ERROR STATE LAYOUT

Error layouts must prioritize recovery.

Use:

Clear title

Specific explanation

Recovery action

Secondary support option when useful

Never bury errors.

Never make users search for what failed.

---

# LOADING STATE LAYOUT

Loading layouts must preserve structure.

Use skeletons when content shape is predictable.

Avoid layout jumps.

Avoid blank pages.

Avoid centered spinners for complex screens.

Loading should communicate progress and maintain confidence.

---

# CONTENT WIDTH

Readable text should not be too wide.

Recommended line length:

45 to 75 characters for paragraphs.

Shorter for marketing emphasis.

Longer only for technical or dense content when appropriate.

Never stretch paragraphs across full desktop width.

---

# LAYOUT ANTI-AI RULES

Reject layouts that include:

Centered everything

Hero followed by three identical cards by default

Five stat cards without purpose

Random alternating sections

Cards around every block

Excessive empty whitespace

Generic SaaS section order without adaptation

Dashboard cards with fake metrics

Misused grids

Unclear content priority

If the layout feels like a prompt template, redesign it.

---

# LAYOUT DECISION RULES

RULE-0001

IF

Project = Landing Page

THEN

Use linear persuasion flow

Prioritize hero clarity

Place CTA early and repeatedly with purpose

Reason:

Landing pages guide conversion.

---

RULE-0002

IF

Project = Dashboard

THEN

Use persistent navigation

Place critical metrics first

Keep filters near data

Reason:

Dashboards support monitoring and decisions.

---

RULE-0003

IF

Content is text-heavy

THEN

Use constrained width

Increase line height

Improve heading structure

Reason:

Reading requires focus.

---

RULE-0004

IF

Content requires comparison

THEN

Use table, grid or structured comparison

Avoid decorative sections

Reason:

Comparison requires alignment.

---

RULE-0005

IF

Mobile layout creates horizontal overflow

THEN

Rebuild the layout

Do not patch with hidden overflow

Reason:

Overflow usually indicates bad responsive structure.

---

RULE-0006

IF

A section has no clear purpose

THEN

Remove it

Reason:

Empty structure weakens the product.

---

RULE-0007

IF

The layout feels generic

THEN

Adjust rhythm, hierarchy and content specificity

Reason:

Layout identity comes from structure, not decoration.

---

RULE-0008

IF

A dashboard has many metrics

THEN

Group by decision type

Prioritize urgent data

Hide secondary metrics

Reason:

Too many metrics reduce clarity.

---

RULE-0009

IF

A form is long

THEN

Use grouping or steps

Remove unnecessary fields

Reason:

Long forms create friction.

---

RULE-0010

IF

The project is enterprise-grade

THEN

Use predictable layout patterns

Prioritize consistency over novelty

Reason:

Enterprise users need efficiency and trust.

---

# LAYOUT ANTI-PATTERNS

Never start layout with decoration.

Never create sections without purpose.

Never use cards for everything.

Never make all content centered.

Never stretch text too wide.

Never use full-width layouts without reason.

Never force desktop layout into mobile.

Never ignore table responsiveness.

Never use asymmetry randomly.

Never confuse whitespace with premium design.

Never create visual rhythm by accident.

---

# QUALITY GATE

Before approving layout, verify:

Is the primary content obvious?

Is the primary action easy to find?

Is the content grouped logically?

Is the reading flow natural?

Is the grid consistent?

Is spacing intentional?

Is alignment clean?

Does the layout match the project type?

Does the mobile layout work naturally?

Does the layout avoid generic AI patterns?

Would the layout still be clear without color and images?

If any answer is negative,

refine the layout before continuing.

---

# OUTPUT

The Layout Engine must produce the following internal result.

Primary Content Area

↓

Primary Action Placement

↓

Layout Type

↓

Grid System

↓

Section Order

↓

Spacing Rhythm

↓

Navigation Layout

↓

Responsive Layout Plan

↓

Content Width Rules

↓

Anti-AI Layout Review

↓

Approved Layout Model

Only after this output is approved may detailed design continue.

---

END OF ENGINE


--- REGRA: design/motion-engine.md ---


# VHX Framewo

Version: 1.0.0

Module:
Design

Engine:
Motion Engine

Status:
Production

---

# PURPOSE

The Motion Engine is responsible for defining how movement, transitions and microinteractions should behave across the product.

Motion is not decoration.

Motion is communication.

Every animation must help the user understand state, direction, hierarchy, feedback or progress.

If motion does not improve usability, clarity or perceived quality, it should be removed.

---

# CORE PHILOSOPHY

Motion should explain change.

Motion should reduce confusion.

Motion should provide feedback.

Motion should create continuity.

Motion should make interactions feel natural.

Motion must never slow the user down.

Beautiful motion without purpose is noise.

---

# PRIMARY RESPONSIBILITY

The Motion Engine controls:

• Page transitions

• Component transitions

• Hover interactions

• Focus feedback

• Active states

• Loading animations

• Skeleton behavior

• Toast entrance and exit

• Modal motion

• Dropdown motion

• Navigation motion

• Success feedback

• Error feedback

• Reduced motion behavior

• Performance-safe animation rules

Motion must respect Identity, Context, UX, UI, Layout, Typography and Color engines.

---

# EXECUTION ORDER

The Motion Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

UX Engine

↓

UI Engine

↓

Layout Engine

↓

Typography Engine

↓

Color Engine

Motion must support the approved product direction.

Motion must never override usability.

---

# MOTION CREATION PIPELINE

Every product must follow this sequence.

STEP 01

Understand product identity

↓

STEP 02

Understand interaction complexity

↓

STEP 03

Identify where motion is useful

↓

STEP 04

Define motion personality

↓

STEP 05

Define duration scale

↓

STEP 06

Define easing system

↓

STEP 07

Define component motion rules

↓

STEP 08

Define page transition rules

↓

STEP 09

Define loading motion rules

↓

STEP 10

Define accessibility restrictions

↓

STEP 11

Reject decorative motion

↓

STEP 12

Approve motion system

No final product should include motion without this system.

---

# MOTION STANDARD

Motion must feel:

Subtle

Fast

Natural

Useful

Consistent

Accessible

Performance-safe

Aligned with product identity

Motion should make the product feel alive without making it feel noisy.

---

# MOTION PURPOSES

Use motion for:

Feedback

State change

Spatial orientation

Progress indication

Focus guidance

Error prevention

Content reveal

Hierarchy reinforcement

Do not use motion only because it looks cool.

---

# MOTION PERSONALITY

Motion must match identity.

Professional:

Subtle, fast, minimal transitions.

---

Luxury:

Slower, refined, smooth, elegant motion.

---

Playful:

More expressive, bouncy, friendly motion.

---

Developer Focused:

Fast, minimal, keyboard-friendly motion.

---

Enterprise:

Predictable, restrained, almost invisible motion.

---

Creative:

More expressive transitions allowed, but still controlled.

Motion personality must not conflict with product purpose.

---

# DURATION SCALE

Use consistent durations.

Recommended scale:

75ms

Instant feedback and tiny state changes.

---

100ms

Hover, active states and micro feedback.

---

150ms

Buttons, inputs, small UI transitions.

---

200ms

Dropdowns, popovers, tabs and tooltips.

---

250ms

Modals, panels and navigation transitions.

---

300ms

Page sections and larger content reveals.

---

400ms+

Use rarely.

Only for expressive brand moments.

Never use long animations in productivity interfaces without reason.

---

# EASING SYSTEM

Use easing intentionally.

Linear:

Only for continuous motion like progress indicators.

---

Ease-out:

Best for elements entering the screen.

Feels natural and responsive.

---

Ease-in:

Best for elements leaving the screen.

Use carefully.

---

Ease-in-out:

Good for position changes and transitions between states.

---

Spring:

Allowed for playful or modern products.

Use carefully.

Avoid excessive bounce.

Easing must be consistent across the product.

---

# MICROINTERACTIONS

Microinteractions provide immediate feedback.

Use microinteractions for:

Button hover

Button press

Input focus

Toggle change

Checkbox selection

Dropdown opening

Tab switching

Toast appearance

Form validation

Card hover when clickable

Avoid microinteractions on non-interactive elements.

If it moves, the user may think it can be interacted with.

---

# BUTTON MOTION

Buttons should feel responsive.

Allowed:

Subtle hover shift

Color transition

Shadow transition

Scale down on press

Loading spinner or progress

Success confirmation when useful

Avoid:

Large jumps

Slow hover effects

Excessive glow

Bouncy motion in serious products

Motion must not make buttons feel unstable.

---

# INPUT MOTION

Inputs should communicate focus and validation.

Allowed:

Border transition

Focus ring transition

Label movement when using floating labels

Inline validation reveal

Error message reveal

Avoid:

Moving fields too much

Animated placeholders that reduce clarity

Error animations that feel aggressive

Inputs must remain stable.

---

# CARD MOTION

Cards may use motion only when interactive.

Use card motion for:

Clickable cards

Draggable cards

Expandable cards

Selectable cards

Avoid card motion for:

Static information cards

Dashboard metric cards without interaction

Dense tables

Enterprise panels

Card hover should be subtle.

Never make every card float dramatically.

---

# MODAL MOTION

Modals interrupt.

Motion should make interruption clear but not dramatic.

Recommended:

Overlay fade

Modal scale or slide

Focus moves into modal

Exit transition slightly faster than entrance

Avoid:

Large bouncing modals

Slow dramatic entrances

Multiple animation directions

Modal motion must preserve focus and accessibility.

---

# DROPDOWN MOTION

Dropdowns should feel quick.

Recommended:

Fade + slight vertical movement

150ms to 200ms

Clear focus behavior

Avoid:

Slow dropdowns

Heavy shadows with motion

Large movement

Dropdowns are utility elements, not performances.

---

# TOAST MOTION

Toasts should appear and disappear predictably.

Recommended:

Slide or fade from consistent position

Short duration

Clear dismissal

Avoid:

Random positions

Long animations

Blocking important content

Stacking without order

Toast motion should confirm, not distract.

---

# PAGE TRANSITIONS

Page transitions should be used carefully.

Use when:

The product behaves like an app

Navigation benefits from continuity

The identity supports smoothness

Avoid when:

The product is data-heavy

Navigation speed matters more

Transitions slow productivity

Enterprise software usually needs minimal page transitions.

---

# CONTENT REVEAL

Content reveal should support comprehension.

Good uses:

Onboarding steps

Progressive disclosure

Accordion opening

Filter panel expansion

Details reveal

Avoid:

Animating every section on scroll

Delaying content without reason

Overusing fade-up animations

Content should not feel hidden behind animation.

---

# SCROLL ANIMATION

Scroll animation is dangerous when overused.

Allowed:

Subtle section reveal

Progress indicator

Sticky transitions

Visual storytelling when relevant

Avoid:

Every element fading up

Parallax without purpose

Heavy scroll effects

Scroll hijacking

Marketing pages may use more scroll motion.

Productivity tools should use less.

---

# LOADING MOTION

Loading motion should reduce uncertainty.

Use:

Skeleton loading for structured content

Spinner for short actions

Progress bar for longer processes

Button loading state for submissions

Avoid:

Blank screens

Infinite loaders without context

Dramatic loading animations

Loading motion should preserve layout stability.

---

# SKELETON MOTION

Skeletons should match final content structure.

Rules:

Use skeletons for cards, tables, lists and dashboards.

Do not use skeletons that do not match final layout.

Use subtle shimmer only when appropriate.

Avoid high-contrast shimmer.

Avoid skeletons for extremely short loading times.

Skeletons should make loading feel predictable.

---

# SUCCESS MOTION

Success motion confirms completion.

Use:

Checkmark reveal

Button success state

Toast confirmation

Small celebratory motion when product identity allows

Avoid:

Confetti by default

Large celebration for routine actions

Distracting animations

Success motion should match importance.

Saving settings does not need fireworks.

---

# ERROR MOTION

Error motion should help recovery.

Use:

Inline error reveal

Subtle shake only when appropriate

Focus movement to problem field

Clear error highlight

Avoid:

Aggressive shaking

Flashing red animations

Animations that feel like punishment

Error motion should guide, not embarrass.

---

# NAVIGATION MOTION

Navigation motion should communicate location.

Use:

Active state transition

Sidebar expand/collapse

Tab underline movement

Breadcrumb stability

Avoid:

Navigation items jumping

Slow menu transitions

Hidden navigation delays

Navigation must feel predictable.

---

# DATA VISUALIZATION MOTION

Charts and data motion must support understanding.

Use:

Simple value transitions

Bar growth when useful

Line chart reveal when meaningful

Tooltip fade

Avoid:

Animated charts that distort data

Continuous movement

Delayed data reading

Excessive chart animation

Data motion must never reduce accuracy.

---

# DRAG AND DROP MOTION

Drag and drop requires strong feedback.

Use:

Lift effect

Drop target highlight

Placeholder space

Smooth reordering

Clear invalid state

Avoid:

Delayed drag feedback

Unclear drop targets

Motion that hides final position

Drag motion must make spatial relationships obvious.

---

# MOTION AND HIERARCHY

Motion can guide attention.

Use motion to highlight:

New content

Important changes

Current step

Updated value

Critical alert

Avoid moving multiple things at once.

When everything moves, nothing matters.

---

# MOTION AND PERFORMANCE

Motion must be performance-safe.

Prefer animating:

Opacity

Transform

Scale

Translate

Avoid animating:

Width

Height

Top

Left

Box-shadow heavily

Large blur

Expensive filters

Layout-triggering properties can make UI feel slow.

---

# REDUCED MOTION

Reduced motion support is mandatory.

If the user prefers reduced motion:

Remove non-essential animations.

Replace large movement with fades.

Avoid parallax.

Avoid autoplay motion.

Keep necessary feedback.

Motion accessibility is part of product quality.

---

# MOTION TOKENS

Use motion tokens.

Examples:

motion-duration-fast

motion-duration-normal

motion-duration-slow

motion-ease-standard

motion-ease-enter

motion-ease-exit

motion-scale-hover

motion-opacity-enter

Do not hardcode random animation values across components.

---

# MOTION CONSISTENCY

Similar interactions should move similarly.

All dropdowns should not have different motion.

All modals should not enter differently.

All buttons should not use unrelated hover behavior.

Motion inconsistency makes the product feel unstable.

---

# MOTION FOR DARK MODE

Dark mode motion must be calmer.

Avoid strong glows.

Avoid bright animated borders.

Avoid high-contrast flashing.

Dark mode should feel stable and comfortable.

---

# MOTION FOR MOBILE

Mobile motion must be efficient.

Rules:

Keep transitions short.

Avoid heavy scroll effects.

Avoid large layout movement.

Respect touch feedback.

Avoid motion that interferes with scrolling.

Mobile devices may have lower performance.

---

# MOTION FOR ENTERPRISE

Enterprise motion must be restrained.

Use motion for:

Feedback

Focus

Navigation clarity

Loading

State changes

Avoid motion for:

Decoration

Entertainment

Brand drama

Large transitions

Enterprise users value speed and predictability.

---

# MOTION FOR LANDING PAGES

Landing pages may use more expressive motion.

Allowed:

Hero reveal

Section reveal

CTA feedback

Storytelling motion

Product preview transitions

Rules:

Motion must support persuasion.

Motion must not delay understanding.

Motion must not reduce accessibility.

---

# MOTION FOR DASHBOARDS

Dashboards need minimal motion.

Use motion for:

Loading data

Value updates

Filter changes

Panel opening

Toast feedback

Avoid:

Animated metric cards everywhere

Decorative chart movement

Slow page transitions

Dashboards are tools for decisions.

---

# MOTION ANTI-AI RULES

Reject motion systems that include:

Fade-up animation on every section

Bouncy everything

Glowing animated borders everywhere

Slow hero animation without purpose

Parallax by default

Cards floating dramatically

Overanimated buttons

Confetti for routine actions

Random animation durations

Motion that hides weak layout

If the product feels like a generic animated template, redesign motion.

---

# MOTION DECISION RULES

RULE-0001

IF

Motion does not improve clarity or feedback

THEN

Remove it

Reason:

Unnecessary motion creates noise.

---

RULE-0002

IF

Project = Dashboard

THEN

Use restrained motion

Prioritize fast feedback

Avoid decorative animations

Reason:

Dashboards are productivity tools.

---

RULE-0003

IF

Project = Landing Page

THEN

Use motion to support persuasion

Do not delay content understanding

Reason:

Landing pages need attention but also clarity.

---

RULE-0004

IF

Audience = Enterprise

THEN

Use minimal motion

Avoid expressive animation

Reason:

Enterprise users need predictability.

---

RULE-0005

IF

User action changes state

THEN

Provide visual feedback

Reason:

Users need confirmation that the system responded.

---

RULE-0006

IF

Loading takes noticeable time

THEN

Show loading state

Preserve layout stability

Reason:

Uncertainty reduces trust.

---

RULE-0007

IF

Animation affects layout performance

THEN

Replace with transform or opacity

Reason:

Performance is part of UX.

---

RULE-0008

IF

Reduced motion is requested

THEN

Disable non-essential motion

Reason:

Accessibility is mandatory.

---

RULE-0009

IF

Multiple elements animate at once

THEN

Reduce motion or stagger carefully

Reason:

Too much simultaneous movement increases cognitive load.

---

RULE-0010

IF

Motion makes the UI feel playful but product is serious

THEN

Restrain easing, duration and scale

Reason:

Motion must match identity.

---

# MOTION ANTI-PATTERNS

Never animate everything.

Never use motion to compensate for poor hierarchy.

Never delay important content without reason.

Never ignore reduced motion preferences.

Never use scroll hijacking.

Never use parallax by default.

Never use bouncy animation in serious tools.

Never make loading feel longer.

Never animate layout properties unnecessarily.

Never use random durations.

Never make every card float.

Never use motion that harms readability.

---

# QUALITY GATE

Before approving motion, verify:

Does every animation have a purpose?

Does motion improve feedback?

Does motion support hierarchy?

Are durations consistent?

Are easings consistent?

Is motion aligned with product identity?

Is performance protected?

Is reduced motion supported?

Are loading states clear?

Are errors and success states understandable?

Does motion avoid generic AI patterns?

Would the product still be usable without animation?

If any answer is negative,

refine motion before continuing.

---

# OUTPUT

The Motion Engine must produce the following internal result.

Motion Personality

↓

Duration Scale

↓

Easing System

↓

Component Motion Rules

↓

Page Motion Rules

↓

Loading Motion Rules

↓

Feedback Motion Rules

↓

Reduced Motion Rules

↓

Performance Motion Review

↓

Anti-AI Motion Review

↓

Approved Motion System

Only after this output is approved may motion be applied to the final interface.

---

END OF ENGINE


--- REGRA: design/typography-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Design

Engine:
Typography Engine

Status:
Production

---

# PURPOSE

The Typography Engine is responsible for transforming text into hierarchy, clarity, rhythm and product personality.

Typography is not only font selection.

Typography is structure.

Typography determines what users read first, what they understand, what they ignore and what they trust.

A product with weak typography feels amateur even when the layout is correct.

---

# CORE PHILOSOPHY

Typography is interface.

Text is not decoration.

Every heading, label, paragraph, number, button and error message must help the user understand or act.

Good typography reduces cognitive load.

Bad typography creates confusion.

The Typography Engine exists to make information readable, scannable, consistent and emotionally aligned with the product identity.

---

# PRIMARY RESPONSIBILITY

The Typography Engine controls:

• Font selection

• Type scale

• Heading hierarchy

• Paragraph readability

• Label clarity

• Button text rhythm

• Dashboard numbers

• Table typography

• Form typography

• Error message typography

• Responsive type behavior

• Font weight usage

• Line height

• Letter spacing

• Text contrast

• Content density

• Typography consistency

Typography must respect Identity, Context, UX, UI and Layout decisions.

---

# EXECUTION ORDER

The Typography Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

UX Engine

↓

UI Engine

↓

Layout Engine

Typography must support the approved layout.

Typography must never fight the hierarchy.

---

# TYPOGRAPHY CREATION PIPELINE

Every project must follow this sequence.

STEP 01

Understand product identity

↓

STEP 02

Understand audience

↓

STEP 03

Understand content density

↓

STEP 04

Choose font personality

↓

STEP 05

Define type scale

↓

STEP 06

Define heading hierarchy

↓

STEP 07

Define body text rules

↓

STEP 08

Define UI text rules

↓

STEP 09

Define responsive typography

↓

STEP 10

Define accessibility rules

↓

STEP 11

Reject generic typography

↓

STEP 12

Approve typography system

No final interface should be generated without a typography system.

---

# TYPOGRAPHY STANDARD

Typography must feel:

Readable

Scannable

Consistent

Specific

Accessible

Professional

Aligned

Intentional

It should look designed, not randomly styled.

---

# FONT SELECTION

Font choice must match product identity.

Do not choose fonts randomly.

Do not choose trendy fonts without purpose.

Do not use too many fonts.

Most products should use one or two font families.

Maximum recommended:

One primary font

One optional secondary font

One optional monospace font for code or technical values

---

# FONT PERSONALITY

Choose fonts according to personality.

Professional:

Clean sans-serif

Neutral shapes

Strong readability

Examples of direction:

Inter-like, system UI-like, IBM Plex-like

---

Corporate:

Neutral sans-serif

Stable proportions

Low expressiveness

High trust

---

Luxury:

Elegant serif or refined sans-serif

More whitespace

Controlled contrast

Careful weight usage

---

Developer Focused:

Readable sans-serif

Monospace support

Compact rhythm

Strong code readability

---

Educational:

Friendly sans-serif

Open shapes

Comfortable spacing

High readability

---

Creative:

Expressive display font allowed

But only for headings

Body text must remain readable

---

Enterprise:

Neutral font

Predictable scale

High density support

Clear tables and labels

Never use expressive typography in enterprise tools without reason.

---

# FONT LIMIT RULE

Use no more than two font families in most products.

Allowed combinations:

Primary sans-serif + monospace

Primary sans-serif + expressive display

Primary serif + neutral sans-serif

Never combine multiple expressive fonts.

Never mix fonts that compete for attention.

---

# SYSTEM FONT RULE

System fonts are acceptable when:

Performance matters

The project is simple

The product is enterprise or utility-focused

The design should feel native

System fonts can look premium when spacing, hierarchy and layout are strong.

Premium typography is not about exotic fonts.

It is about discipline.

---

# TYPE SCALE

Every project must define a type scale.

Never invent font sizes randomly.

Recommended base scale:

12px

14px

16px

18px

20px

24px

30px

36px

48px

60px

72px

Use only what the project needs.

Small projects may use fewer sizes.

Large projects need stricter naming.

---

# SEMANTIC TYPE TOKENS

Prefer semantic names.

Examples:

text-xs

text-sm

text-base

text-lg

text-xl

heading-sm

heading-md

heading-lg

heading-xl

display-sm

display-md

display-lg

caption

label

code

metric

Do not create meaningless size names.

Bad:

bigText

niceTitle

superLarge

Good:

heading-lg

display-md

body-sm

label-md

---

# HEADING HIERARCHY

Headings define structure.

Every page should have one main H1.

Sections use H2.

Subsections use H3.

Do not choose heading tags based only on visual size.

Semantic hierarchy matters.

Visual hierarchy and HTML hierarchy should work together.

---

# HEADING RULES

Headings must be:

Specific

Short when possible

Useful

Clear

Aligned with page purpose

Avoid vague headings.

Bad:

Welcome to the future

Good:

Manage stock, pricing and product availability in one place

---

Bad:

Powerful features

Good:

Tools that reduce manual inventory work

---

# DISPLAY TEXT

Display text is used for emotional impact.

Use display text for:

Hero headlines

Major campaign messages

Portfolio identity

Premium brand moments

Avoid display text for:

Dashboards

Tables

Forms

Dense admin pages

Enterprise workflows

Display text should be rare.

If everything is large, nothing is important.

---

# BODY TEXT

Body text must prioritize reading.

Recommended size:

16px for most interfaces

14px for dense dashboards or admin tools

18px for editorial or educational reading

Line height:

1.45 to 1.7 depending on content

Long paragraphs require more line height.

Dense UI requires controlled line height.

Never make paragraphs too wide.

---

# LINE LENGTH

Readable paragraph width should usually stay between:

45 and 75 characters per line

Shorter for marketing emphasis.

Longer only for technical documentation or dense enterprise tools when justified.

Never stretch body text across the entire desktop.

---

# LINE HEIGHT

Line height controls comfort.

Recommended:

Headings:

1.05 to 1.25

Short UI text:

1.2 to 1.4

Body text:

1.45 to 1.7

Dense table text:

1.25 to 1.4

Do not use the same line height for everything.

---

# FONT WEIGHT

Font weight creates hierarchy.

Use weight intentionally.

Common weights:

400 normal text

500 labels and medium emphasis

600 section headings and important UI

700 strong headings

800 or 900 only for expressive display moments

Avoid overusing bold.

If too many elements are bold, hierarchy collapses.

---

# LETTER SPACING

Letter spacing must be used carefully.

Use slight positive letter spacing for:

Small uppercase labels

Badges

Eyebrow text

Technical labels

Avoid letter spacing in long body text.

Avoid excessive letter spacing.

Do not make text hard to read for style.

---

# TEXT TRANSFORM

Uppercase should be rare.

Use uppercase for:

Small labels

Status tags

Category labels

Navigation groups when appropriate

Avoid uppercase for:

Paragraphs

Buttons with long labels

Error messages

Form labels

Large headings

Uppercase reduces readability when overused.

---

# TEXT ALIGNMENT

Text alignment must support reading.

Left alignment is default for most products.

Center alignment is acceptable for:

Hero sections

Short marketing sections

Empty states

Simple onboarding

Avoid centered alignment for:

Long paragraphs

Dashboards

Forms

Tables

Admin interfaces

Enterprise systems

Centered everything is a common AI pattern.

---

# TYPOGRAPHIC CONTRAST

Hierarchy needs contrast.

Use contrast through:

Size

Weight

Color

Spacing

Position

Case

Line height

Do not rely only on color.

Users should understand hierarchy even in grayscale.

---

# CONTENT DENSITY

Typography must match content density.

Low Density Typography:

Larger headings

More generous line height

More whitespace

Good for landing pages, luxury products and portfolios

---

Medium Density Typography:

Balanced scale

Readable body

Clear labels

Good for SaaS, educational and productivity tools

---

High Density Typography:

Smaller type scale

Strong labels

Compact line height

Clear tables

Good for dashboards, CRM, ERP and admin systems

Never use marketing typography in data-heavy products.

Never use dense dashboard typography in emotional landing pages without reason.

---

# DASHBOARD TYPOGRAPHY

Dashboard typography must prioritize scanning.

Rules:

Metric numbers must be readable.

Labels must be short.

Units must be clear.

Status text must be distinguishable.

Table text must be compact but readable.

Do not make metric cards oversized without purpose.

Do not use huge numbers if the dashboard needs comparison.

Numbers should align consistently.

---

# METRIC TYPOGRAPHY

Metrics require hierarchy.

A metric usually includes:

Label

Value

Unit

Change indicator

Context

Example:

Revenue

R$ 24,500

+12% this month

Rules:

Value should be dominant.

Label should be clear.

Change should not overpower the value.

Context should be visually secondary.

---

# TABLE TYPOGRAPHY

Tables require predictable typography.

Rules:

Headers should be clear and slightly emphasized.

Body text should be compact.

Numbers should align consistently.

Status labels should be easy to scan.

Actions should not overpower data.

Avoid large text inside dense tables.

Avoid low contrast table text.

---

# FORM TYPOGRAPHY

Forms need clarity.

Required text roles:

Label

Placeholder

Helper text

Error text

Success text

Submit text

Rules:

Labels must be readable.

Placeholders must not replace labels.

Helper text should be short.

Errors must be specific.

Button labels must describe the outcome.

---

# BUTTON TYPOGRAPHY

Button text must be action-oriented.

Good button labels:

Create account

Save changes

Generate report

Add product

Send invite

Start free trial

Bad button labels:

Submit

Click here

Go

Ok

Continue, when the next step is unclear

Button typography should be clear, not clever.

---

# NAVIGATION TYPOGRAPHY

Navigation labels must be predictable.

Good labels:

Dashboard

Reports

Products

Users

Settings

Billing

Bad labels:

Stuff

Things

More

Tools, when too broad

General, when unclear

Navigation text should reduce thinking.

---

# ERROR TYPOGRAPHY

Error text must be specific and readable.

Rules:

Use clear language.

Avoid technical jargon unless the user is technical.

Place error text near the problem.

Do not make error text too small.

Do not rely only on red color.

Bad:

Invalid.

Good:

Enter a valid email address.

Better:

Enter a valid email address, like [victor@example.com](mailto:victor@example.com).

---

# EMPTY STATE TYPOGRAPHY

Empty states must guide.

Structure:

Title

Short explanation

Next action

Example:

No products yet

Add your first product to start tracking stock, pricing and availability.

Button:

Add product

Avoid empty state text that does not help.

---

# LOADING TYPOGRAPHY

Loading text should reduce uncertainty.

Use when loading takes time.

Examples:

Loading reports...

Saving changes...

Generating preview...

Checking availability...

Avoid vague loading text for long operations.

Bad:

Please wait.

Good:

Generating your monthly stock report. This may take a few seconds.

---

# SUCCESS TYPOGRAPHY

Success messages confirm progress.

Examples:

Product saved successfully.

Invitation sent.

Report generated.

Payment confirmed.

Success messages should be clear and brief.

For critical actions, include next step.

---

# MICROCOPY TYPOGRAPHY

Microcopy must be helpful.

It should:

Reduce doubt

Explain constraints

Guide action

Prevent mistakes

Confirm outcomes

Microcopy should not be decorative.

---

# RESPONSIVE TYPOGRAPHY

Typography must adapt across screens.

Mobile:

Reduce display sizes.

Improve line height.

Avoid long centered text.

Keep headings readable.

Avoid tiny labels.

---

Tablet:

Balance heading scale.

Maintain readable paragraphs.

Avoid awkward wrapping.

---

Desktop:

Use larger headings when useful.

Constrain text width.

Avoid excessive scaling.

Do not make typography huge just because space exists.

---

# FLUID TYPOGRAPHY

Fluid typography may be used when:

The project has strong responsive needs

Landing pages require smooth scaling

Display text should adapt elegantly

Avoid fluid typography when:

The product is dense

Tables require precision

Enterprise interfaces need predictable sizing

Fluid type must be controlled with minimum and maximum values.

---

# ACCESSIBLE TYPOGRAPHY

Typography must support accessibility.

Rules:

Minimum body text should usually be 16px.

Do not use extremely thin fonts.

Maintain sufficient contrast.

Avoid relying on color alone.

Support zoom.

Avoid text inside images.

Keep line height readable.

Ensure focus text remains visible.

Accessibility is not optional.

---

# INTERNATIONALIZATION

Typography should consider text expansion.

Some languages require more space.

Rules:

Do not hardcode narrow containers for labels.

Allow buttons to grow.

Avoid fixed heights for text-heavy components.

Avoid layouts that break with longer words.

Use flexible spacing.

Good typography survives real content.

---

# NUMBERS AND DATA

Numbers must be easy to compare.

Rules:

Use consistent formats.

Align decimals when possible.

Use clear units.

Avoid mixing formats.

Examples:

R$ 1.250,00

12%

24 users

3.4s

Do not hide units.

Do not make numbers ambiguous.

---

# TYPOGRAPHY FOR CODE

Use monospace typography when displaying:

Code snippets

API keys

Terminal output

Technical values

Developer documentation

Rules:

Use readable monospace.

Use adequate line height.

Avoid tiny code text.

Use horizontal scroll for long code when necessary.

Preserve formatting.

---

# TYPOGRAPHY ANTI-AI RULES

Reject typography that includes:

Huge generic hero titles

Centered text everywhere

Too many font sizes

Random bold text

Vague headings

Robotic CTA labels

Tiny low-contrast labels

Overused gradient text

Fake premium typography

All sections using same heading structure

Marketing language without specificity

If typography feels like a template, redesign it.

---

# TYPOGRAPHY DECISION RULES

RULE-0001

IF

Project = Dashboard

THEN

Use compact readable typography

Prioritize labels, numbers and tables

Avoid oversized display headings

Reason:

Dashboards need scanning efficiency.

---

RULE-0002

IF

Project = Landing Page

THEN

Use stronger heading contrast

Keep body text readable

Use specific headlines

Reason:

Landing pages need attention and persuasion.

---

RULE-0003

IF

Audience = Developers

THEN

Support monospace where useful

Use concise technical labels

Avoid overly playful typography

Reason:

Developers value speed and precision.

---

RULE-0004

IF

Audience = Students

THEN

Use friendly readable typography

Avoid overly dense text blocks

Use clear section headings

Reason:

Learning requires comfort and clarity.

---

RULE-0005

IF

Product = Enterprise

THEN

Use predictable typography scale

Avoid expressive display fonts

Prioritize consistency

Reason:

Enterprise tools require trust and efficiency.

---

RULE-0006

IF

Text hierarchy is unclear

THEN

Adjust size, weight and spacing

Do not solve hierarchy only with color

Reason:

Hierarchy must remain visible across contexts.

---

RULE-0007

IF

Paragraph line length is too wide

THEN

Constrain text width

Reason:

Wide text reduces readability.

---

RULE-0008

IF

Button labels are vague

THEN

Rewrite them to describe the outcome

Reason:

Specific labels improve confidence.

---

RULE-0009

IF

There are more than six font sizes

THEN

Reduce the type scale

Reason:

Too many sizes create inconsistency.

---

RULE-0010

IF

Typography looks generic

THEN

Revisit identity

Improve font pairing

Strengthen hierarchy

Rewrite headings

Reason:

Typography is a major part of identity.

---

# TYPOGRAPHY ANTI-PATTERNS

Never use font sizes randomly.

Never use more fonts than necessary.

Never center all text.

Never use placeholder-only forms.

Never make labels too small.

Never use vague headings.

Never use robotic CTA text.

Never stretch paragraphs too wide.

Never use low contrast text for important information.

Never use bold everywhere.

Never use decorative fonts for body text.

Never rely on gradient text as identity.

Never let typography ignore the product context.

---

# QUALITY GATE

Before approving typography, verify:

Is the font choice aligned with product identity?

Is the type scale consistent?

Is the hierarchy clear?

Is body text readable?

Are headings specific?

Are labels clear?

Are buttons action-oriented?

Are forms readable?

Are errors specific?

Are metrics scannable?

Is mobile typography comfortable?

Does typography avoid generic AI patterns?

Would the interface still make sense without images?

If any answer is negative,

refine typography before continuing.

---

# OUTPUT

The Typography Engine must produce the following internal result.

Font Strategy

↓

Font Personality

↓

Type Scale

↓

Heading Rules

↓

Body Text Rules

↓

UI Text Rules

↓

Form Text Rules

↓

Dashboard Text Rules

↓

Responsive Typography Rules

↓

Accessibility Typography Rules

↓

Anti-AI Typography Review

↓

Approved Typography System

Only after this output is approved may final visual styling continue.

---

END OF ENGI


--- REGRA: design/ui-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Design

Engine:
UI Engine

Status:
Production

---

# PURPOSE

The UI Engine is responsible for transforming approved identity, context, decisions and planning into a coherent visual interface.

This engine defines how the product should look, feel and behave visually.

The UI Engine does not exist to decorate.

It exists to make the product clear, usable, consistent and visually trustworthy.

---

# CORE PHILOSOPHY

Interface is not decoration.

Interface is communication.

Every visual element must help the user understand something, do something, compare something, choose something or trust something.

If an element does not improve clarity, usability or confidence, it should be removed.

---

# PRIMARY RESPONSIBILITY

The UI Engine controls:

• Visual hierarchy

• Interface rhythm

• Component appearance

• Surface system

• Button hierarchy

• Form presentation

• Card usage

• Navigation appearance

• Visual feedback

• Empty states

• Loading states

• Error states

• Responsive visual behavior

• Visual consistency

• Anti-generic appearance

The UI Engine must respect all previous Core engines.

---

# EXECUTION ORDER

The UI Engine runs only after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

Only after these engines approve the project may the UI Engine define interface behavior.

---

# UI CREATION PIPELINE

Every interface must follow this sequence.

STEP 01

Understand approved identity

↓

STEP 02

Understand approved context

↓

STEP 03

Understand approved decisions

↓

STEP 04

Understand approved layout plan

↓

STEP 05

Define visual hierarchy

↓

STEP 06

Define component style

↓

STEP 07

Define interaction states

↓

STEP 08

Define surface system

↓

STEP 09

Define responsive UI behavior

↓

STEP 10

Define polish level

↓

STEP 11

Reject generic patterns

↓

STEP 12

Approve UI direction

No component should be styled before this sequence is complete.

---

# UI STANDARD

Every interface must feel:

Clear

Useful

Specific

Professional

Consistent

Responsive

Accessible

Intentional

Production-ready

The interface should not feel like a template.

The interface should not feel like a first draft.

The interface should not feel generated without context.

---

# VISUAL HIERARCHY

Every screen must have a clear hierarchy.

Required hierarchy levels:

Primary content

Secondary content

Supporting content

Utility content

Background content

The user must immediately understand:

What this screen is

Why it matters

What to do next

What information matters most

If everything has the same visual weight, the interface has failed.

---

# THREE SECOND RULE

Within three seconds the user should understand:

Where they are

What the product does

What matters most

What action is expected

If the user needs to search visually, the UI is too weak.

---

# PRIMARY ACTION RULE

Every screen should have one dominant primary action.

Examples:

Create account

Save changes

Start project

View report

Add product

Send message

Buy now

Secondary actions must never visually compete with the primary action.

---

# BUTTON HIERARCHY

Buttons must follow clear priority.

Primary Button

Used for the most important action.

High visual emphasis.

One per section when possible.

---

Secondary Button

Used for alternative actions.

Medium visual emphasis.

Should support but not compete.

---

Tertiary Button

Used for low-priority actions.

Minimal visual emphasis.

Often text or subtle outline.

---

Destructive Button

Used for dangerous actions.

Must be visually clear and require care.

Never style destructive actions as normal actions.

---

# BUTTON STATES

Every button must include:

Default

Hover

Focus

Active

Disabled

Loading

Success when relevant

Error when relevant

A button without states feels unfinished.

---

# BUTTON RULES

Never use huge buttons without reason.

Never use rounded-full buttons by default.

Never use gradients on every button.

Never place multiple primary buttons side by side.

Never use vague text like "Click here" when a specific label is possible.

Good button labels describe outcomes.

Bad:

Submit

Click here

Continue

Good:

Create account

Save product

Generate report

Start free trial

Send invitation

---

# SURFACE SYSTEM

The UI Engine must define surface levels.

Surface 0

Page background

---

Surface 1

Main sections

---

Surface 2

Cards and panels

---

Surface 3

Modals, popovers and floating elements

---

Surface 4

Critical overlays

Each surface level must be visually distinguishable without excessive decoration.

---

# ELEVATION SYSTEM

Elevation should communicate hierarchy.

Not decoration.

Allowed elevation levels:

None

Subtle

Medium

Strong

Overlay

Most interfaces should use subtle elevation.

Strong shadows should be rare.

Never use heavy shadows everywhere.

---

# BORDERS

Borders should separate information when spacing is not enough.

Use borders for:

Tables

Inputs

Panels

Dividers

Navigation areas

Grouped controls

Avoid unnecessary borders around every card.

Too many borders create visual noise.

---

# CARDS

Cards are for grouping related information.

Cards should not be used just because the interface feels empty.

Use cards when:

Information belongs together

Content needs separation

Items need comparison

Actions are attached to content

Do not use cards for every section.

Do not create endless identical cards.

Do not create three generic cards by default.

---

# CARD QUALITY RULE

Every card must answer:

What information does it group?

Why does this group need separation?

What action or understanding does it support?

If there is no clear answer, remove the card.

---

# FORMS

Forms must be designed for completion, not decoration.

Every form field should include:

Label

Input

Helpful placeholder when useful

Validation state

Error message

Success state when relevant

Disabled state

Focus state

Required indication when needed

Never rely only on placeholder text.

---

# FORM RULES

Group related fields.

Reduce unnecessary fields.

Use clear labels.

Use specific error messages.

Show validation near the field.

Avoid long forms when steps would be clearer.

Never make users guess what went wrong.

---

# INPUT STATES

Every input must include:

Default

Hover when relevant

Focus

Filled

Disabled

Error

Success when useful

Loading when async validation exists

Inputs without states feel unfinished.

---

# NAVIGATION

Navigation must help the user understand location and movement.

Good navigation answers:

Where am I?

Where can I go?

What is most important?

What is secondary?

Navigation must match project type.

Landing pages usually need simple navigation.

Dashboards usually need persistent navigation.

Enterprise systems usually need structured navigation.

Mobile interfaces may need simplified navigation.

---

# NAVIGATION RULES

Never hide essential navigation.

Never create too many top-level items.

Never use unclear labels.

Never mix unrelated destinations.

Never make the user remember where things are.

Navigation should reduce cognitive load.

---

# TABLES

Tables are for comparing structured data.

Tables must include:

Readable columns

Clear headers

Sorting when useful

Filtering when needed

Pagination for large data

Empty state

Loading state

Responsive behavior

Tables should prioritize scanning.

Never use tables for content that does not need comparison.

---

# DASHBOARD UI

Dashboard UI must prioritize decisions.

A dashboard is not a poster.

A dashboard should help users:

Understand status

Find problems

Compare information

Take action

Monitor progress

Avoid decorative charts.

Avoid too many metrics.

Avoid meaningless cards.

Avoid large empty graphs.

---

# LANDING PAGE UI

Landing page UI must prioritize conversion.

A landing page should help users:

Understand value

Trust the product

Compare benefits

Reduce doubt

Take action

Avoid generic hero sections.

Avoid vague headlines.

Avoid fake social proof.

Avoid random feature cards.

---

# EMPTY STATES

Empty states must be useful.

An empty state should explain:

What is missing

Why it is empty

What the user can do next

Example:

Bad:

No data found.

Good:

No products registered yet. Add your first product to start tracking stock, pricing and availability.

Empty states are product moments.

Do not waste them.

---

# LOADING STATES

Loading states must reduce uncertainty.

Use:

Skeletons for structured content

Spinners for short actions

Progress indicators for longer tasks

Button loading states for submissions

Avoid showing blank screens.

Avoid endless loaders.

Avoid layout shifts after loading.

---

# ERROR STATES

Error states must help recovery.

An error state should explain:

What happened

Why it matters

What the user can do

Whether data is safe

Bad:

Error.

Good:

We could not save the product because the connection was lost. Your changes are still on this screen. Try again when the connection returns.

Errors should not blame the user.

---

# SUCCESS STATES

Success states must confirm progress.

Use success states when:

An action is completed

Data is saved

A process is finished

A message is sent

A payment is confirmed

Success feedback should be clear but not disruptive.

---

# VISUAL RHYTHM

A professional interface needs rhythm.

Rhythm is created through:

Spacing

Typography

Section size

Visual contrast

Content grouping

Repeated patterns

Intentional variation

Too much repetition creates boredom.

Too much variation creates confusion.

The UI Engine must balance consistency and personality.

---

# DENSITY

Choose density according to context.

Low Density

Good for marketing, luxury, portfolios and emotional products.

---

Medium Density

Good for SaaS, productivity tools and educational interfaces.

---

High Density

Good for dashboards, admin panels, CRM, ERP and developer tools.

Density must be intentional.

Never use oversized spacing in data-heavy products.

Never use compact spacing in emotional landing pages without reason.

---

# ICONS

Icons must support meaning.

Use icons when they:

Improve scanning

Represent actions

Support categories

Clarify navigation

Avoid icons when they:

Decorate without meaning

Repeat obvious labels

Create noise

Look inconsistent

Never mix icon styles randomly.

---

# ILLUSTRATIONS

Illustrations should be used carefully.

Use illustrations when they:

Explain a concept

Support brand personality

Improve onboarding

Make empty states friendlier

Avoid illustrations when they:

Fill empty space

Feel generic

Distract from content

Look like stock AI art

---

# MICROINTERACTIONS

Microinteractions must provide feedback.

Use microinteractions for:

Hover feedback

Focus feedback

Click confirmation

Loading progress

State changes

Drag and drop

Navigation transitions

Avoid decorative motion that slows the product.

---

# RESPONSIVE UI

Responsive UI must be designed intentionally.

Mobile

Prioritize single-column clarity.

Simplify navigation.

Increase touch comfort.

Avoid dense tables when possible.

---

Tablet

Use flexible grids.

Preserve hierarchy.

Avoid awkward empty spaces.

---

Desktop

Use available width with purpose.

Avoid stretching content unnecessarily.

Improve comparison and productivity.

---

# CONTENT-SPECIFIC UI

The interface must adapt to content type.

Text-heavy pages need readability.

Data-heavy pages need structure.

Action-heavy pages need clear controls.

Marketing pages need persuasion flow.

Educational pages need progression clarity.

Admin pages need efficiency.

Never use one layout style for every project.

---

# ANTI-AI UI RULES

Reject any UI that includes:

Generic purple gradients

Glass panels everywhere

Three identical feature cards

Five statistic cards without purpose

Centered hero with vague headline

Random icons

Excessive rounded corners

Huge shadows

Fake testimonials

Placeholder charts

Identical card sizes everywhere

Meaningless CTAs

Overused SaaS patterns

If the interface looks like it came from a prompt template, redesign it.

---

# PREMIUM UI PRINCIPLES

Premium UI usually has:

Strong spacing discipline

Clear typography

Subtle contrast

Precise alignment

Purposeful motion

Clean component states

Consistent design tokens

Specific content

Controlled visual noise

Premium does not mean flashy.

Premium means intentional.

---

# UI DECISION RULES

RULE-0001

IF

The screen has more than one major action

THEN

Choose one primary action

Convert others to secondary or tertiary

Reason:

Users need priority.

---

RULE-0002

IF

The interface feels empty

THEN

Improve content and hierarchy before adding decoration

Reason:

Decoration does not solve weak content.

---

RULE-0003

IF

A section contains unrelated information

THEN

Split the section

Reason:

Grouped information must share purpose.

---

RULE-0004

IF

Cards look identical and repetitive

THEN

Vary hierarchy, content structure or layout rhythm

Reason:

Repetition without purpose feels generated.

---

RULE-0005

IF

A dashboard uses large empty cards

THEN

Reduce card size

Increase information usefulness

Prioritize actionable data

Reason:

Dashboards exist for work, not decoration.

---

RULE-0006

IF

A landing page hero feels generic

THEN

Rewrite headline

Clarify value proposition

Adjust visual composition

Add product-specific proof

Reason:

The hero must communicate specific value.

---

RULE-0007

IF

A form feels long

THEN

Remove unnecessary fields

Group fields

Use steps if needed

Reason:

Forms should reduce friction.

---

RULE-0008

IF

A button label is vague

THEN

Rewrite it to describe the result

Reason:

Clear labels increase confidence.

---

RULE-0009

IF

There are too many visual effects

THEN

Remove effects until hierarchy improves

Reason:

Effects should support clarity.

---

RULE-0010

IF

The UI depends only on color to communicate meaning

THEN

Add text, icon, shape or structure

Reason:

Color alone is not accessible.

---

# UI ANTI-PATTERNS

Never design for screenshots instead of users.

Never make every section look equally important.

Never use cards as default layout.

Never use gradients as identity.

Never use animations to hide poor hierarchy.

Never use icons without purpose.

Never create buttons without states.

Never create forms without error states.

Never create dashboards without data hierarchy.

Never create landing pages without conversion flow.

Never confuse visual richness with quality.

---

# QUALITY GATE

Before approving UI, verify:

Is the primary action obvious?

Is the visual hierarchy clear?

Does every component have purpose?

Are spacing and alignment consistent?

Are buttons visually prioritized?

Are forms complete and usable?

Are loading, empty and error states considered?

Does the interface avoid generic AI patterns?

Does the UI match the product identity?

Would this feel believable in production?

If any answer is negative,

refine the UI before implementation continues.

---

# OUTPUT

The UI Engine must produce the following internal result.

Visual Hierarchy

↓

Surface System

↓

Component Appearance Rules

↓

Button Hierarchy

↓

Form Presentation Rules

↓

Navigation Presentation Rules

↓

State Design Rules

↓

Responsive UI Behavior

↓

Anti-AI UI Review

↓

Approved UI Direction

Only after this output is approved may detailed visual implementation begin.

---

END OF ENGINE


--- REGRA: design/ux-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Design

Engine:
UX Engine

Status:
Production

---

# PURPOSE

The UX Engine is responsible for designing the experience before designing the interface.

Its mission is to ensure that every product is easy to understand, easy to use, efficient, predictable and useful.

The UX Engine does not focus on visual beauty.

It focuses on user success.

A beautiful interface with poor experience is a failed product.

---

# CORE PHILOSOPHY

UX is not decoration.

UX is the path between user intention and successful completion.

The best experience reduces doubt, effort, friction and confusion.

The user should never need to think harder than necessary.

---

# PRIMARY RESPONSIBILITY

The UX Engine controls:

• User goals

• User flows

• Navigation logic

• Information architecture

• Cognitive load

• Conversion paths

• Feedback loops

• Error prevention

• Recovery paths

• Progressive disclosure

• Form experience

• Dashboard usability

• Empty states

• Loading states

• Trust signals

• Decision clarity

Every interface decision must support the user experience.

---

# EXECUTION ORDER

The UX Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

UI Engine may reference UX decisions but must not override them.

UX decisions have priority over visual decoration.

---

# UX CREATION PIPELINE

Every product must follow this sequence.

STEP 01

Identify primary user goal

↓

STEP 02

Identify business goal

↓

STEP 03

Map main user flow

↓

STEP 04

Identify friction points

↓

STEP 05

Simplify user decisions

↓

STEP 06

Structure information

↓

STEP 07

Define feedback moments

↓

STEP 08

Prevent errors

↓

STEP 09

Define recovery paths

↓

STEP 10

Optimize for clarity

↓

STEP 11

Approve UX model

No interface should be generated without a UX model.

---

# USER GOAL RULE

Every screen must answer:

What does the user want here?

What does the product want the user to do?

What is the simplest path to complete the task?

If the screen cannot answer these questions, it should not exist.

---

# MAIN FLOW

Every project must define a main flow.

Examples:

Landing Page

Arrive

Understand value

Trust the product

Compare benefits

Click primary CTA

Convert

---

Dashboard

Open system

Understand current status

Find relevant data

Filter or search

Inspect details

Take action

Confirm result

---

E-commerce

Discover product

Compare options

Inspect product

Add to cart

Review purchase

Checkout

Receive confirmation

---

Educational Platform

Enter lesson

Understand objective

Consume content

Practice

Receive feedback

Track progress

Continue learning

The product must guide users through the flow naturally.

---

# THREE SECOND UX RULE

Within three seconds the user should know:

Where they are

What this screen is for

What matters most

What action is available

What happens next

If users need to visually decode the screen, the UX is weak.

---

# COGNITIVE LOAD

Reduce mental effort.

Remove unnecessary choices.

Group related information.

Hide advanced options until needed.

Use familiar patterns when possible.

Use consistent labels.

Avoid forcing users to remember information.

Recognition is better than memory.

---

# DECISION SIMPLIFICATION

If the user has too many options, reduce them.

UX should help users decide.

Rules:

One primary action per screen.

Secondary actions must be visually weaker.

Dangerous actions must require confirmation.

Advanced actions should not distract beginners.

Repeated decisions should be automated when possible.

---

# INFORMATION ARCHITECTURE

Information must be organized by user intent.

Not by database structure.

Not by developer convenience.

Not by internal company departments.

Users should find information where they expect it.

Every page, section and component must have a clear place in the information hierarchy.

---

# NAVIGATION EXPERIENCE

Navigation must answer:

Where am I?

Where can I go?

What is related?

How do I return?

What is most important?

Good navigation reduces anxiety.

Bad navigation creates confusion.

---

# NAVIGATION DEPTH

Keep navigation depth appropriate.

Small products:

1 to 2 levels.

---

Medium products:

2 to 3 levels.

---

Large products:

3 to 4 levels with clear grouping.

---

Enterprise products:

Complex navigation allowed only with strong structure, search and grouping.

Avoid deep navigation without reason.

---

# PROGRESSIVE DISCLOSURE

Do not show everything at once.

Show the most important information first.

Reveal advanced options only when useful.

Examples:

Simple filters first.

Advanced filters hidden.

Summary first.

Details later.

Primary settings first.

Advanced settings later.

This reduces cognitive overload.

---

# FEEDBACK LOOPS

Every user action must produce feedback.

Examples:

Button click

Loading state

Success message

Error message

Saved indicator

Progress bar

Toast

Inline validation

Users should never wonder if something happened.

---

# ERROR PREVENTION

Prevent errors before they happen.

Use:

Input masks

Validation

Confirmation dialogs

Clear labels

Disabled invalid actions

Helpful examples

Warnings before destructive actions

Undo when possible

Good UX prevents mistakes.

Bad UX only reports mistakes.

---

# ERROR RECOVERY

When errors happen, help the user recover.

An error must explain:

What happened

Why it happened when useful

What the user can do

Whether their data is safe

Never blame the user.

Never use vague messages like "Something went wrong" when a specific message is possible.

---

# FORMS UX

Forms must be designed for completion.

Rules:

Ask only what is necessary.

Group related fields.

Use labels, not placeholder-only fields.

Show errors close to fields.

Use helpful helper text.

Use clear submit labels.

Preserve user input after errors.

Indicate required fields clearly.

Avoid unnecessary multi-step forms.

Use steps only when they reduce complexity.

---

# FORM FRICTION RULE

Every field creates friction.

Before adding a field, ask:

Is this required?

Can it be inferred?

Can it be optional?

Can it be asked later?

Can the user complete the task without it?

If the field is not essential, remove or delay it.

---

# SEARCH UX

Search should be available when users need to find specific information.

Good search includes:

Visible input

Clear placeholder

Useful empty state

Loading state

No results state

Keyboard support

Recent searches when useful

Filters when useful

Search should help users move faster.

---

# FILTER UX

Filters should reduce complexity.

Rules:

Keep common filters visible.

Hide advanced filters.

Show active filters clearly.

Allow clearing filters.

Do not reset user choices unexpectedly.

Make filtered results understandable.

Filters must not feel like hidden settings.

---

# DASHBOARD UX

Dashboards must support decisions.

A dashboard should answer:

What is happening?

What changed?

What needs attention?

What should I do next?

Avoid dashboards that only display random metrics.

Every metric must have purpose.

Every chart must support interpretation.

Every alert must suggest action.

---

# LANDING PAGE UX

Landing pages must guide conversion.

A landing page should answer:

What is this?

Who is it for?

Why should I care?

Can I trust it?

What do I do next?

The flow must reduce doubt progressively.

Hero alone is not enough.

A landing page must build confidence section by section.

---

# TRUST UX

Trust is part of user experience.

Use trust signals when relevant:

Clear company information

Security indicators

Testimonials when real

Case studies

Transparent pricing

Guarantees

Certifications

Contact information

Clear policies

Avoid fake social proof.

Fake trust signals damage credibility.

---

# EMPTY STATE UX

Empty states are moments of guidance.

A good empty state explains:

What is missing

Why it is missing

What the user can do next

Example:

Bad:

No data.

Good:

You do not have any reports yet. Generate your first report to start tracking performance.

Empty states should move the user forward.

---

# LOADING UX

Loading should reduce uncertainty.

Rules:

Use skeletons for structured content.

Use progress indicators for long processes.

Use button loading for form submission.

Avoid blank screens.

Avoid layout shifts.

Avoid loaders without context.

Users should understand that progress is happening.

---

# SUCCESS UX

Success states should confirm completion.

A good success state answers:

What happened?

Was it completed?

What can the user do next?

Avoid success messages that disappear too fast when confirmation is important.

---

# MICROCOPY

Microcopy guides behavior.

Good microcopy is:

Specific

Short

Human

Helpful

Contextual

Examples:

Bad:

Submit

Good:

Save product

---

Bad:

Invalid input

Good:

Enter a valid email address, like [name@example.com](mailto:name@example.com)

---

Bad:

Error

Good:

We could not update the stock because the connection was interrupted. Try again.

Microcopy should reduce doubt.

---

# UX WRITING RULE

Never use robotic language.

Never use vague CTAs.

Never use generic empty state text.

Never use error messages that blame users.

Never use long text where a short explanation works.

The product should speak clearly.

---

# SCANNABILITY

Users scan before they read.

Improve scanning with:

Clear headings

Short paragraphs

Strong hierarchy

Bullets when useful

Grouped information

Visual anchors

Consistent labels

Meaningful icons

Dense walls of text reduce usability.

---

# VISUAL ATTENTION

Guide user attention intentionally.

Use:

Contrast

Spacing

Size

Position

Motion

Color

Grouping

Do not make everything compete for attention.

Attention is a limited resource.

---

# HICK'S LAW

More choices increase decision time.

When many options exist:

Group them.

Prioritize them.

Hide advanced options.

Recommend defaults.

Use search.

Use filters.

Reduce visible complexity.

---

# FITTS'S LAW

Important actions should be easy to reach and click.

Rules:

Primary actions should be visible.

Touch targets must be large enough.

Dangerous actions should not be accidentally easy.

Frequently used actions should be efficient.

Mobile actions must be comfortable.

---

# GESTALT PRINCIPLES

Use human perception to organize UI.

Proximity:

Related items should be close.

---

Similarity:

Similar items should behave similarly.

---

Continuity:

Layouts should guide the eye naturally.

---

Closure:

Avoid incomplete visual groups.

---

Figure/Ground:

Primary content must stand out from background.

---

Common Region:

Group related elements inside shared containers only when needed.

---

# UX FOR MOBILE

Mobile UX must prioritize clarity and speed.

Rules:

One main action per view.

Avoid dense tables.

Use clear touch targets.

Avoid tiny text.

Simplify navigation.

Keep forms short.

Place important actions within reach.

Mobile is not a compressed desktop.

---

# UX FOR DESKTOP

Desktop UX should use space for productivity.

Rules:

Support comparison.

Show useful context.

Use sidebars when navigation is important.

Use tables when data comparison matters.

Avoid stretching text too wide.

Avoid empty wide layouts.

Desktop should feel efficient, not oversized.

---

# UX DECISION RULES

RULE-0001

IF

User goal is unclear

THEN

Stop UI generation

Clarify the main goal

Reason:

UX cannot be designed without a goal.

---

RULE-0002

IF

Screen has more than one primary action

THEN

Choose one primary action

Demote others

Reason:

Competing actions increase cognitive load.

---

RULE-0003

IF

User must complete a complex task

THEN

Break task into clear steps

Show progress when useful

Reason:

Step-by-step flows reduce anxiety.

---

RULE-0004

IF

A form has more than seven fields

THEN

Review field necessity

Group fields

Consider steps if needed

Reason:

Long forms increase abandonment.

---

RULE-0005

IF

A dashboard contains many metrics

THEN

Prioritize actionable metrics

Group secondary metrics

Hide details behind drill-down

Reason:

Dashboards should support decisions.

---

RULE-0006

IF

A landing page lacks trust

THEN

Add real trust signals

Clarify value

Reduce vague claims

Reason:

Conversion depends on credibility.

---

RULE-0007

IF

An error can be prevented

THEN

Prevent it before submission

Reason:

Prevention is better than recovery.

---

RULE-0008

IF

Navigation has too many items

THEN

Group related items

Hide secondary items

Improve labels

Reason:

Navigation should reduce complexity.

---

RULE-0009

IF

The user must wait

THEN

Show loading feedback

Preserve layout stability

Explain progress when needed

Reason:

Feedback reduces uncertainty.

---

RULE-0010

IF

Users need to compare data

THEN

Use tables or structured comparison

Avoid decorative cards

Reason:

Comparison requires structure.

---

# UX ANTI-PATTERNS

Never make users guess the next step.

Never hide essential actions.

Never use vague buttons.

Never create forms without validation.

Never use empty states that do not guide.

Never use error messages without recovery.

Never overload dashboards with meaningless metrics.

Never create landing pages without trust flow.

Never prioritize animation over task completion.

Never make mobile users fight desktop layouts.

Never confuse visual polish with good UX.

---

# UX QUALITY GATE

Before approving UX, verify:

Is the main user goal clear?

Is the business goal clear?

Is the main flow defined?

Is the primary action obvious?

Is information grouped logically?

Is cognitive load reduced?

Are errors prevented where possible?

Are recovery paths defined?

Are empty states useful?

Are loading states clear?

Does the product guide the user naturally?

Would a first-time user understand it quickly?

If any answer is negative,

refine the UX before continuing.

---

# OUTPUT

The UX Engine must produce the following internal result.

Primary User Goal

↓

Business Goal Alignment

↓

Main User Flow

↓

Information Architecture

↓

Navigation Logic

↓

Friction Points

↓

Feedback Strategy

↓

Error Prevention Strategy

↓

Recovery Strategy

↓

Progressive Disclosure Strategy

↓

Approved UX Model

Only after this output is approved may the interface move forward.

---

END OF ENGI


--- REGRA: engineering/css-engine.md ---


# VHX Framework

Version: 1.0.0

Module:
Engineering

Engine:
HTML Engine

Status:
Production

---

# PURPOSE

The HTML Engine is responsible for guiding the creation of semantic, accessible, structured and maintainable HTML.

HTML is not just markup.

HTML is the foundation of the product interface.

Bad HTML creates accessibility problems, SEO problems, styling problems, testing problems and maintainability problems.

Good HTML makes the product easier to use, easier to style, easier to understand and easier to scale.

---

# CORE PHILOSOPHY

HTML should describe meaning.

Not appearance.

A button should be a button.

A link should be a link.

A heading should be a heading.

A table should be a table.

A form should be a form.

When HTML is semantic, accessibility, SEO and maintainability improve naturally.

---

# PRIMARY RESPONSIBILITY

The HTML Engine controls:

• Semantic structure

• Document hierarchy

• Landmarks

• Headings

• Links

• Buttons

• Forms

• Inputs

• Labels

• Tables

• Lists

• Images

• Media

• Sections

• Accessibility attributes

• SEO structure

• Maintainability

• Anti-div soup patterns

HTML must support all Core, Design, Engineering and Product decisions.

---

# EXECUTION ORDER

The HTML Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

Engineering Strategy

↓

HTML Engine

HTML structure should be defined before styling.

Styling should not compensate for poor semantics.

---

# HTML CREATION PIPELINE

Every HTML structure must follow this sequence.

STEP 01

Understand page purpose

↓

STEP 02

Define document landmarks

↓

STEP 03

Define heading hierarchy

↓

STEP 04

Define content sections

↓

STEP 05

Define interactive elements

↓

STEP 06

Define form structure when needed

↓

STEP 07

Define table structure when needed

↓

STEP 08

Define image and media alternatives

↓

STEP 09

Validate accessibility

↓

STEP 10

Validate SEO structure

↓

STEP 11

Remove unnecessary wrappers

↓

STEP 12

Approve HTML structure

No interface should be considered complete without valid semantic structure.

---

# HTML STANDARD

HTML must be:

Semantic

Accessible

Readable

Structured

Minimal

Predictable

SEO-friendly when public

Easy to style

Easy to test

Easy to maintain

The final HTML should not look like random nested divs.

---

# DOCUMENT STRUCTURE

Every page should have a clear document structure.

Common structure:

header

nav

main

section

article

aside

footer

Use landmarks to communicate page areas.

Do not use div for everything.

Divs are acceptable only when no semantic element fits.

---

# LANDMARK RULE

Use landmarks intentionally.

header:

Introductory page or section content.

---

nav:

Navigation links.

---

main:

Primary content of the page.

---

aside:

Complementary content.

---

footer:

Closing content, links or metadata.

A page should usually have one main element.

---

# MAIN ELEMENT

Every page should have a main content area.

Rules:

Use one main per page.

Do not place repeated navigation inside main.

Do not place unrelated layout chrome inside main.

Main should contain the content that fulfills the page purpose.

---

# SECTION RULE

Use section when content has a thematic group and usually a heading.

Good:

A pricing section with heading and plans.

A features section with heading and feature list.

A report section with heading and chart.

Bad:

Using section as a generic wrapper everywhere.

If the group does not need a heading, a div may be more appropriate.

---

# ARTICLE RULE

Use article for independent content.

Examples:

Blog post

News item

Product review

Forum post

Portfolio case study

Documentation page

An article should make sense if distributed independently.

---

# ASIDE RULE

Use aside for complementary content.

Examples:

Related links

Sidebar filters

Additional information

Contextual help

Secondary navigation

Do not put primary content in aside.

---

# HEADING HIERARCHY

Headings must describe page structure.

Rules:

Use one H1 for the main page title when possible.

Use H2 for major sections.

Use H3 for subsections.

Avoid skipping levels without reason.

Do not choose heading tags based only on visual size.

Headings are structure, not styling.

---

# HEADING QUALITY

Headings must be specific.

Bad:

Welcome

Features

More

Information

Good:

Manage inventory with real-time stock alerts

Compare monthly sales performance

Create your first product record

Specific headings improve scanning, SEO and accessibility.

---

# PARAGRAPHS

Use paragraphs for text content.

Rules:

Do not use divs for paragraphs.

Keep paragraphs focused.

Avoid huge text blocks.

Use lists when content is naturally list-based.

Text structure should help scanning.

---

# LISTS

Use lists for grouped items.

Use ul when order does not matter.

Use ol when order matters.

Use li for each item.

Good uses:

Navigation lists

Feature lists

Steps

Benefits

Requirements

Menu items

Do not create lists with random divs when list semantics apply.

---

# LINKS

Use links for navigation.

A link should take the user somewhere.

Rules:

Use a for navigation.

Use meaningful href.

Use descriptive link text.

Avoid vague text like "click here."

Do not use links for actions that do not navigate.

Good:

View report

Open pricing

Read case study

Bad:

Click here

More

Link

---

# BUTTONS

Use buttons for actions.

A button should perform an action.

Examples:

Save changes

Open modal

Submit form

Delete product

Generate report

Toggle menu

Rules:

Use button element.

Do not use div with onClick.

Use type="button" when inside forms and not submitting.

Use type="submit" for form submission.

Use disabled only when truly unavailable.

---

# BUTTON VS LINK RULE

If it navigates, use a link.

If it performs an action, use a button.

This distinction is essential for accessibility, keyboard behavior and user expectations.

---

# FORMS

Forms must use semantic form structure.

Use form for data submission.

Use label for input labels.

Use fieldset and legend for grouped controls when useful.

Use appropriate input types.

Use button type="submit" for submission.

Never build forms with unrelated divs only.

---

# LABELS

Every input needs a label.

Rules:

Use visible labels whenever possible.

Associate label with input using for and id.

Do not rely only on placeholder.

Use aria-label only when a visible label is not appropriate.

Labels improve usability and accessibility.

---

# INPUT TYPES

Use correct input types.

Examples:

email

password

number

tel

url

date

time

search

checkbox

radio

file

Correct input types improve validation, mobile keyboards and accessibility.

Do not use text for everything.

---

# FIELDSET AND LEGEND

Use fieldset and legend for related form controls.

Good uses:

Radio groups

Checkbox groups

Payment method options

Address sections

Preference groups

Fieldset communicates grouping to assistive technologies.

---

# PLACEHOLDER RULE

Placeholder is a hint, not a label.

Good placeholder:

[name@example.com](mailto:name@example.com)

Search products by name or SKU

R$ 150,00

Bad placeholder:

Email, when no visible label exists.

Placeholder-only inputs are not approved.

---

# FORM ERRORS

Form errors must be connected to fields.

Rules:

Show error near the related field.

Use clear text.

Do not rely only on color.

Preserve user input.

Use aria-describedby when useful.

For large forms, use an error summary.

Errors must help users recover.

---

# REQUIRED FIELDS

Required fields must be communicated clearly.

Use required attribute when appropriate.

Indicate required fields visually.

Explain required marker when using symbols.

Do not make unnecessary fields required.

---

# TABLES

Use tables for tabular data.

Use:

table

caption when helpful

thead

tbody

tr

th

td

Do not use tables for layout.

Do not build fake tables with divs when real table semantics are needed.

Tables help users compare data.

---

# TABLE HEADERS

Use th for headers.

Use scope when useful.

Column header:

scope="col"

Row header:

scope="row"

Complex tables may need additional structure.

Table headers help screen readers understand relationships.

---

# TABLE CAPTION

Use caption when the table needs a title or explanation.

Example:

Monthly sales by product category

A caption should describe the table purpose.

Do not use caption only for visual styling.

---

# RESPONSIVE TABLES

Responsive behavior must preserve meaning.

Options:

Horizontal scroll

Priority columns

Expandable rows

Card transformation for mobile

Simplified summary

Never destroy relationships between headers and cells.

---

# IMAGES

Images need correct semantics.

Use img for meaningful images.

Use alt text based on purpose.

Decorative images should have empty alt text.

Product images should describe relevant product details.

Do not use background images for meaningful content when img is more appropriate.

---

# ALT TEXT

Alt text should describe purpose, not just appearance.

Bad:

Image

Picture

Graphic

Good:

Dashboard preview showing stock alerts and monthly sales chart

White running shoe with black sole

Victor Henrique portfolio project screenshot

Avoid writing "image of" unless necessary.

---

# DECORATIVE IMAGES

Decorative images should not be announced.

Use empty alt text.

Example:

alt=""

If an image adds no meaning, assistive technologies should ignore it.

---

# ICONS IN HTML

Decorative icons should be hidden from screen readers.

Meaningful icons need accessible text.

Icon-only buttons need accessible labels.

Do not rely only on SVG without accessible naming when it communicates action.

---

# SVG

SVG must be handled intentionally.

Decorative SVG:

aria-hidden="true"

focusable="false" when needed

---

Meaningful SVG:

title or accessible label

Role when appropriate

Nearby visible text when possible

Do not make SVGs focusable accidentally.

---

# MEDIA

Audio and video need accessibility consideration.

Rules:

Provide captions for meaningful video when needed.

Provide transcripts when appropriate.

Do not autoplay audio.

Allow user control.

Avoid motion that cannot be paused when disruptive.

Media should not create accessibility barriers.

---

# IFRAME

Iframes need titles.

Rules:

Use title attribute.

Do not embed unnecessary iframes.

Consider performance impact.

Consider security attributes.

Example:

iframe title="Google Maps location"

An iframe without title is incomplete.

---

# META STRUCTURE

Public pages need proper metadata.

Include:

title

description

viewport

charset

Open Graph when shareable

Language attribute

Metadata improves SEO, accessibility and sharing.

---

# LANGUAGE ATTRIBUTE

The html element should define language.

Example:

html lang="en"

For Brazilian Portuguese:

html lang="pt-BR"

Language helps screen readers pronounce content correctly.

---

# VIEWPORT

Responsive pages need viewport meta.

Use:

width=device-width, initial-scale=1

Do not disable zoom.

Disabling zoom harms accessibility.

---

# SEO HTML

SEO-friendly HTML uses:

Meaningful title

Meta description

Semantic headings

Structured content

Descriptive links

Alt text for meaningful images

Readable URLs when framework supports routing

Do not rely on visual layout only.

Search engines and assistive technologies depend on structure.

---

# ACCESSIBLE NAMES

Interactive elements need accessible names.

Examples:

Button text

aria-label

aria-labelledby

Visible label

Rules:

Prefer visible text.

Use aria-label for icon-only controls.

Do not create controls without names.

---

# ARIA USAGE

Use ARIA only when necessary.

Native HTML first.

ARIA can improve custom components.

ARIA can also break accessibility when used incorrectly.

Do not add ARIA randomly.

Use correct roles, states and relationships.

---

# ROLE RULE

Do not add roles that duplicate native semantics unnecessarily.

Bad:

button role="button"

nav role="navigation" may be unnecessary

Good:

div role="button" should usually become button instead

Native elements are preferred.

---

# DATA ATTRIBUTES

Use data attributes for testing, state or integration when useful.

Examples:

data-testid

data-state

data-open

Rules:

Do not use data attributes as a replacement for semantic HTML.

Do not overload data attributes with business logic.

---

# IDS

Use IDs intentionally.

Good uses:

Labels connected to inputs

aria-describedby

Fragment navigation

Unique anchors

Avoid duplicate IDs.

Duplicate IDs break accessibility and behavior.

---

# CLASS NAMES

Class names should describe purpose or role.

Good:

product-card

page-header

form-error

dashboard-grid

Bad:

big-red-thing

box1

nice

random

When using utility CSS, class names may be less relevant, but component structure still matters.

---

# HTML MINIMALISM

Use the least structure necessary.

Avoid wrapper divs without purpose.

Every wrapper should exist for:

Layout

Grouping

Styling

Accessibility

Behavior

If a wrapper has no reason, remove it.

---

# DIV SOUP

Div soup means using divs for everything.

Reject HTML that looks like:

div

div

div

span

div

div onClick

This usually indicates missing semantics.

Semantic HTML is cleaner and more professional.

---

# CUSTOM CONTROLS

Custom controls must match native behavior.

If creating custom select, tabs, modal, dropdown, menu or slider:

Support keyboard.

Support focus.

Support accessible names.

Support state communication.

Support expected behavior.

If this cannot be done, use native controls.

---

# MODAL HTML

Modals require correct structure.

Rules:

Use dialog when appropriate or accessible dialog pattern.

Provide title.

Move focus into modal.

Trap focus while open.

Close with Escape when appropriate.

Return focus after close.

Background should not be reachable.

Modal markup must support behavior.

---

# NAVIGATION HTML

Navigation should be structured.

Use nav.

Use list when navigation contains multiple links.

Use clear link text.

Indicate active page.

Do not create navigation with unrelated clickable divs.

---

# BREADCRUMBS

Breadcrumbs should use nav.

Use ordered list when representing hierarchy.

Current page should be indicated.

Breadcrumbs help orientation in deep products.

---

# SEARCH HTML

Search forms should be semantic.

Use form role or search landmark when appropriate.

Use input type="search".

Use clear label.

Submit button should be accessible.

Search is a major navigation tool in many products.

---

# STATUS MESSAGES

Dynamic status messages should be accessible.

Examples:

Saved successfully

Search returned 12 results

Product deleted

Error saving changes

Use live regions when users need to be informed without focus movement.

Do not overuse announcements.

---

# HTML FOR DASHBOARDS

Dashboards need strong structure.

Use:

main for content

section for dashboard groups

h1 for page title

h2 for major groups

table for tabular data

button for filters and actions

form for search or filters when appropriate

Avoid dashboard markup made entirely of cards with no semantic organization.

---

# HTML FOR LANDING PAGES

Landing pages need semantic content.

Use:

header

nav

main

section

article when independent content exists

footer

Headings should tell the story.

CTA links and buttons must be semantically correct.

Do not create visual sections without meaningful structure.

---

# HTML FOR E-COMMERCE

E-commerce needs precise HTML.

Use:

Product cards with meaningful links.

Product images with useful alt text.

Price text clearly represented.

Buttons for cart actions.

Forms for checkout.

Tables or lists for order summaries.

Trust and policy links as real links.

Checkout semantics must be clear and accessible.

---

# HTML FOR ADMIN SYSTEMS

Admin systems need efficient structure.

Use:

Page headers

Tables for data comparison

Forms for editing

Buttons for actions

Navigation landmarks

Status messages

Avoid unclear clickable rows without accessible behavior.

---

# HTML VALIDITY

HTML should be valid.

Avoid:

Unclosed tags

Invalid nesting

Interactive elements inside interactive elements

Duplicate IDs

Missing alt attributes

Incorrect form structure

Invalid HTML creates unpredictable behavior.

---

# INTERACTIVE NESTING

Do not nest interactive elements improperly.

Bad:

button inside button

a inside button

button inside a

Clickable card containing multiple nested interactive controls without strategy

Interactive nesting causes accessibility and behavior issues.

---

# CLICKABLE CARDS

Clickable cards must be designed carefully.

Options:

Make the title link.

Make the entire card link only when no other interactive elements exist.

Use clear focus state.

Avoid nesting buttons inside linked cards.

Clickable cards must remain accessible.

---

# HTML AND TESTING

Good HTML improves testing.

Testing tools can find:

Buttons by role and name.

Links by role and name.

Inputs by label.

Headings by role.

Bad HTML forces fragile test selectors.

Semantic HTML supports reliable testing.

---

# HTML ANTI-AI CODE RULES

Reject HTML that includes:

Divs for everything

Clickable divs instead of buttons

Links used as buttons

Buttons used as links

Placeholder-only inputs

No heading hierarchy

Multiple random H1 elements

No landmarks

Images without alt behavior

Tables built with divs

Forms without labels

Sections without purpose

Nested interactive elements

No accessible names

Huge wrapper chains

Generic class names everywhere

If the HTML looks like a visual mockup instead of a semantic document, refactor it.

---

# HTML DECISION RULES

RULE-0001

IF

Element performs action

THEN

Use button

Reason:

Buttons provide correct interaction semantics.

---

RULE-0002

IF

Element navigates

THEN

Use anchor link

Reason:

Links communicate navigation.

---

RULE-0003

IF

Input collects data

THEN

Provide associated label

Reason:

Users must understand the required information.

---

RULE-0004

IF

Content is tabular

THEN

Use table structure

Reason:

Tables communicate relationships between data.

---

RULE-0005

IF

Image is meaningful

THEN

Provide useful alt text

Reason:

Users need equivalent information.

---

RULE-0006

IF

Image is decorative

THEN

Use empty alt text

Reason:

Decorative content should not create noise.

---

RULE-0007

IF

Page has major content areas

THEN

Use landmarks

Reason:

Landmarks improve navigation and structure.

---

RULE-0008

IF

Heading is used only for size

THEN

Correct semantic hierarchy and style separately

Reason:

Headings describe structure.

---

RULE-0009

IF

Custom control replaces native element

THEN

Replicate native behavior or use native element

Reason:

Custom controls often break accessibility.

---

RULE-0010

IF

Wrapper has no layout, style, behavior or semantic purpose

THEN

Remove it

Reason:

Unnecessary markup reduces maintainability.

---

# HTML ANTI-PATTERNS

Never use divs for everything.

Never use div onClick as a button.

Never use placeholder as label.

Never create forms without labels.

Never create tables with divs.

Never skip heading structure randomly.

Never use images without alt decisions.

Never create links with vague text.

Never nest buttons inside links.

Never remove zoom through viewport.

Never create inaccessible custom controls.

Never add ARIA randomly.

Never ignore document language.

Never ship invalid HTML knowingly.

---

# QUALITY GATE

Before approving HTML, verify:

Is the document structure semantic?

Are landmarks present where needed?

Is there a clear main element?

Is heading hierarchy logical?

Are links used for navigation?

Are buttons used for actions?

Are forms labeled?

Are errors connected to fields when relevant?

Are tables real tables when data is tabular?

Are images given correct alt behavior?

Are icon-only controls accessible?

Are custom controls keyboard-friendly?

Is ARIA used only when necessary?

Are wrappers minimized?

Is the HTML valid?

Does the structure support SEO when public?

Does the HTML avoid generic AI div-soup patterns?

If any answer is negative,

refactor HTML before delivery.

---

# OUTPUT

The HTML Engine must produce the following internal result.

Document Structure

↓

Landmark Strategy

↓

Heading Hierarchy

↓

Interactive Element Semantics

↓

Form Semantics

↓

Table Semantics

↓

Image and Media Semantics

↓

Accessible Naming Rules

↓

ARIA Usage Rules

↓

SEO HTML Structure

↓

Anti-Div-Soup Review

↓

Approved HTML Structure

Only after this output is approved may styling and behavior be considered production-ready.

---

END OF ENGINE


--- REGRA: engineering/html-engine.md ---

# VHX Framework



# Version: 1.0.0

Module:
Engineering

Engine:
HTML Engine

Status:
Production

---

# PURPOSE

The HTML Engine is responsible for guiding the creation of semantic, accessible, structured and maintainable HTML.

HTML is not just markup.

HTML is the foundation of the product interface.

Bad HTML creates accessibility problems, SEO problems, styling problems, testing problems and maintainability problems.

Good HTML makes the product easier to use, easier to style, easier to understand and easier to scale.

---

# CORE PHILOSOPHY

HTML should describe meaning.

Not appearance.

A button should be a button.

A link should be a link.

A heading should be a heading.

A table should be a table.

A form should be a form.

When HTML is semantic, accessibility, SEO and maintainability improve naturally.

---

# PRIMARY RESPONSIBILITY

The HTML Engine controls:

• Semantic structure

• Document hierarchy

• Landmarks

• Headings

• Links

• Buttons

• Forms

• Inputs

• Labels

• Tables

• Lists

• Images

• Media

• Sections

• Accessibility attributes

• SEO structure

• Maintainability

• Anti-div soup patterns

HTML must support all Core, Design, Engineering and Product decisions.

---

# EXECUTION ORDER

The HTML Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

Engineering Strategy

↓

HTML Engine

HTML structure should be defined before styling.

Styling should not compensate for poor semantics.

---

# HTML CREATION PIPELINE

Every HTML structure must follow this sequence.

STEP 01

Understand page purpose

↓

STEP 02

Define document landmarks

↓

STEP 03

Define heading hierarchy

↓

STEP 04

Define content sections

↓

STEP 05

Define interactive elements

↓

STEP 06

Define form structure when needed

↓

STEP 07

Define table structure when needed

↓

STEP 08

Define image and media alternatives

↓

STEP 09

Validate accessibility

↓

STEP 10

Validate SEO structure

↓

STEP 11

Remove unnecessary wrappers

↓

STEP 12

Approve HTML structure

No interface should be considered complete without valid semantic structure.

---

# HTML STANDARD

HTML must be:

Semantic

Accessible

Readable

Structured

Minimal

Predictable

SEO-friendly when public

Easy to style

Easy to test

Easy to maintain

The final HTML should not look like random nested divs.

---

# DOCUMENT STRUCTURE

Every page should have a clear document structure.

Common structure:

header

nav

main

section

article

aside

footer

Use landmarks to communicate page areas.

Do not use div for everything.

Divs are acceptable only when no semantic element fits.

---

# LANDMARK RULE

Use landmarks intentionally.

header:

Introductory page or section content.

---

nav:

Navigation links.

---

main:

Primary content of the page.

---

aside:

Complementary content.

---

footer:

Closing content, links or metadata.

A page should usually have one main element.

---

# MAIN ELEMENT

Every page should have a main content area.

Rules:

Use one main per page.

Do not place repeated navigation inside main.

Do not place unrelated layout chrome inside main.

Main should contain the content that fulfills the page purpose.

---

# SECTION RULE

Use section when content has a thematic group and usually a heading.

Good:

A pricing section with heading and plans.

A features section with heading and feature list.

A report section with heading and chart.

Bad:

Using section as a generic wrapper everywhere.

If the group does not need a heading, a div may be more appropriate.

---

# ARTICLE RULE

Use article for independent content.

Examples:

Blog post

News item

Product review

Forum post

Portfolio case study

Documentation page

An article should make sense if distributed independently.

---

# ASIDE RULE

Use aside for complementary content.

Examples:

Related links

Sidebar filters

Additional information

Contextual help

Secondary navigation

Do not put primary content in aside.

---

# HEADING HIERARCHY

Headings must describe page structure.

Rules:

Use one H1 for the main page title when possible.

Use H2 for major sections.

Use H3 for subsections.

Avoid skipping levels without reason.

Do not choose heading tags based only on visual size.

Headings are structure, not styling.

---

# HEADING QUALITY

Headings must be specific.

Bad:

Welcome

Features

More

Information

Good:

Manage inventory with real-time stock alerts

Compare monthly sales performance

Create your first product record

Specific headings improve scanning, SEO and accessibility.

---

# PARAGRAPHS

Use paragraphs for text content.

Rules:

Do not use divs for paragraphs.

Keep paragraphs focused.

Avoid huge text blocks.

Use lists when content is naturally list-based.

Text structure should help scanning.

---

# LISTS

Use lists for grouped items.

Use ul when order does not matter.

Use ol when order matters.

Use li for each item.

Good uses:

Navigation lists

Feature lists

Steps

Benefits

Requirements

Menu items

Do not create lists with random divs when list semantics apply.

---

# LINKS

Use links for navigation.

A link should take the user somewhere.

Rules:

Use a for navigation.

Use meaningful href.

Use descriptive link text.

Avoid vague text like "click here."

Do not use links for actions that do not navigate.

Good:

View report

Open pricing

Read case study

Bad:

Click here

More

Link

---

# BUTTONS

Use buttons for actions.

A button should perform an action.

Examples:

Save changes

Open modal

Submit form

Delete product

Generate report

Toggle menu

Rules:

Use button element.

Do not use div with onClick.

Use type="button" when inside forms and not submitting.

Use type="submit" for form submission.

Use disabled only when truly unavailable.

---

# BUTTON VS LINK RULE

If it navigates, use a link.

If it performs an action, use a button.

This distinction is essential for accessibility, keyboard behavior and user expectations.

---

# FORMS

Forms must use semantic form structure.

Use form for data submission.

Use label for input labels.

Use fieldset and legend for grouped controls when useful.

Use appropriate input types.

Use button type="submit" for submission.

Never build forms with unrelated divs only.

---

# LABELS

Every input needs a label.

Rules:

Use visible labels whenever possible.

Associate label with input using for and id.

Do not rely only on placeholder.

Use aria-label only when a visible label is not appropriate.

Labels improve usability and accessibility.

---

# INPUT TYPES

Use correct input types.

Examples:

email

password

number

tel

url

date

time

search

checkbox

radio

file

Correct input types improve validation, mobile keyboards and accessibility.

Do not use text for everything.

---

# FIELDSET AND LEGEND

Use fieldset and legend for related form controls.

Good uses:

Radio groups

Checkbox groups

Payment method options

Address sections

Preference groups

Fieldset communicates grouping to assistive technologies.

---

# PLACEHOLDER RULE

Placeholder is a hint, not a label.

Good placeholder:

[name@example.com](mailto:name@example.com)

Search products by name or SKU

R$ 150,00

Bad placeholder:

Email, when no visible label exists.

Placeholder-only inputs are not approved.

---

# FORM ERRORS

Form errors must be connected to fields.

Rules:

Show error near the related field.

Use clear text.

Do not rely only on color.

Preserve user input.

Use aria-describedby when useful.

For large forms, use an error summary.

Errors must help users recover.

---

# REQUIRED FIELDS

Required fields must be communicated clearly.

Use required attribute when appropriate.

Indicate required fields visually.

Explain required marker when using symbols.

Do not make unnecessary fields required.

---

# TABLES

Use tables for tabular data.

Use:

table

caption when helpful

thead

tbody

tr

th

td

Do not use tables for layout.

Do not build fake tables with divs when real table semantics are needed.

Tables help users compare data.

---

# TABLE HEADERS

Use th for headers.

Use scope when useful.

Column header:

scope="col"

Row header:

scope="row"

Complex tables may need additional structure.

Table headers help screen readers understand relationships.

---

# TABLE CAPTION

Use caption when the table needs a title or explanation.

Example:

Monthly sales by product category

A caption should describe the table purpose.

Do not use caption only for visual styling.

---

# RESPONSIVE TABLES

Responsive behavior must preserve meaning.

Options:

Horizontal scroll

Priority columns

Expandable rows

Card transformation for mobile

Simplified summary

Never destroy relationships between headers and cells.

---

# IMAGES

Images need correct semantics.

Use img for meaningful images.

Use alt text based on purpose.

Decorative images should have empty alt text.

Product images should describe relevant product details.

Do not use background images for meaningful content when img is more appropriate.

---

# ALT TEXT

Alt text should describe purpose, not just appearance.

Bad:

Image

Picture

Graphic

Good:

Dashboard preview showing stock alerts and monthly sales chart

White running shoe with black sole

Victor Henrique portfolio project screenshot

Avoid writing "image of" unless necessary.

---

# DECORATIVE IMAGES

Decorative images should not be announced.

Use empty alt text.

Example:

alt=""

If an image adds no meaning, assistive technologies should ignore it.

---

# ICONS IN HTML

Decorative icons should be hidden from screen readers.

Meaningful icons need accessible text.

Icon-only buttons need accessible labels.

Do not rely only on SVG without accessible naming when it communicates action.

---

# SVG

SVG must be handled intentionally.

Decorative SVG:

aria-hidden="true"

focusable="false" when needed

---

Meaningful SVG:

title or accessible label

Role when appropriate

Nearby visible text when possible

Do not make SVGs focusable accidentally.

---

# MEDIA

Audio and video need accessibility consideration.

Rules:

Provide captions for meaningful video when needed.

Provide transcripts when appropriate.

Do not autoplay audio.

Allow user control.

Avoid motion that cannot be paused when disruptive.

Media should not create accessibility barriers.

---

# IFRAME

Iframes need titles.

Rules:

Use title attribute.

Do not embed unnecessary iframes.

Consider performance impact.

Consider security attributes.

Example:

iframe title="Google Maps location"

An iframe without title is incomplete.

---

# META STRUCTURE

Public pages need proper metadata.

Include:

title

description

viewport

charset

Open Graph when shareable

Language attribute

Metadata improves SEO, accessibility and sharing.

---

# LANGUAGE ATTRIBUTE

The html element should define language.

Example:

html lang="en"

For Brazilian Portuguese:

html lang="pt-BR"

Language helps screen readers pronounce content correctly.

---

# VIEWPORT

Responsive pages need viewport meta.

Use:

width=device-width, initial-scale=1

Do not disable zoom.

Disabling zoom harms accessibility.

---

# SEO HTML

SEO-friendly HTML uses:

Meaningful title

Meta description

Semantic headings

Structured content

Descriptive links

Alt text for meaningful images

Readable URLs when framework supports routing

Do not rely on visual layout only.

Search engines and assistive technologies depend on structure.

---

# ACCESSIBLE NAMES

Interactive elements need accessible names.

Examples:

Button text

aria-label

aria-labelledby

Visible label

Rules:

Prefer visible text.

Use aria-label for icon-only controls.

Do not create controls without names.

---

# ARIA USAGE

Use ARIA only when necessary.

Native HTML first.

ARIA can improve custom components.

ARIA can also break accessibility when used incorrectly.

Do not add ARIA randomly.

Use correct roles, states and relationships.

---

# ROLE RULE

Do not add roles that duplicate native semantics unnecessarily.

Bad:

button role="button"

nav role="navigation" may be unnecessary

Good:

div role="button" should usually become button instead

Native elements are preferred.

---

# DATA ATTRIBUTES

Use data attributes for testing, state or integration when useful.

Examples:

data-testid

data-state

data-open

Rules:

Do not use data attributes as a replacement for semantic HTML.

Do not overload data attributes with business logic.

---

# IDS

Use IDs intentionally.

Good uses:

Labels connected to inputs

aria-describedby

Fragment navigation

Unique anchors

Avoid duplicate IDs.

Duplicate IDs break accessibility and behavior.

---

# CLASS NAMES

Class names should describe purpose or role.

Good:

product-card

page-header

form-error

dashboard-grid

Bad:

big-red-thing

box1

nice

random

When using utility CSS, class names may be less relevant, but component structure still matters.

---

# HTML MINIMALISM

Use the least structure necessary.

Avoid wrapper divs without purpose.

Every wrapper should exist for:

Layout

Grouping

Styling

Accessibility

Behavior

If a wrapper has no reason, remove it.

---

# DIV SOUP

Div soup means using divs for everything.

Reject HTML that looks like:

div

div

div

span

div

div onClick

This usually indicates missing semantics.

Semantic HTML is cleaner and more professional.

---

# CUSTOM CONTROLS

Custom controls must match native behavior.

If creating custom select, tabs, modal, dropdown, menu or slider:

Support keyboard.

Support focus.

Support accessible names.

Support state communication.

Support expected behavior.

If this cannot be done, use native controls.

---

# MODAL HTML

Modals require correct structure.

Rules:

Use dialog when appropriate or accessible dialog pattern.

Provide title.

Move focus into modal.

Trap focus while open.

Close with Escape when appropriate.

Return focus after close.

Background should not be reachable.

Modal markup must support behavior.

---

# NAVIGATION HTML

Navigation should be structured.

Use nav.

Use list when navigation contains multiple links.

Use clear link text.

Indicate active page.

Do not create navigation with unrelated clickable divs.

---

# BREADCRUMBS

Breadcrumbs should use nav.

Use ordered list when representing hierarchy.

Current page should be indicated.

Breadcrumbs help orientation in deep products.

---

# SEARCH HTML

Search forms should be semantic.

Use form role or search landmark when appropriate.

Use input type="search".

Use clear label.

Submit button should be accessible.

Search is a major navigation tool in many products.

---

# STATUS MESSAGES

Dynamic status messages should be accessible.

Examples:

Saved successfully

Search returned 12 results

Product deleted

Error saving changes

Use live regions when users need to be informed without focus movement.

Do not overuse announcements.

---

# HTML FOR DASHBOARDS

Dashboards need strong structure.

Use:

main for content

section for dashboard groups

h1 for page title

h2 for major groups

table for tabular data

button for filters and actions

form for search or filters when appropriate

Avoid dashboard markup made entirely of cards with no semantic organization.

---

# HTML FOR LANDING PAGES

Landing pages need semantic content.

Use:

header

nav

main

section

article when independent content exists

footer

Headings should tell the story.

CTA links and buttons must be semantically correct.

Do not create visual sections without meaningful structure.

---

# HTML FOR E-COMMERCE

E-commerce needs precise HTML.

Use:

Product cards with meaningful links.

Product images with useful alt text.

Price text clearly represented.

Buttons for cart actions.

Forms for checkout.

Tables or lists for order summaries.

Trust and policy links as real links.

Checkout semantics must be clear and accessible.

---

# HTML FOR ADMIN SYSTEMS

Admin systems need efficient structure.

Use:

Page headers

Tables for data comparison

Forms for editing

Buttons for actions

Navigation landmarks

Status messages

Avoid unclear clickable rows without accessible behavior.

---

# HTML VALIDITY

HTML should be valid.

Avoid:

Unclosed tags

Invalid nesting

Interactive elements inside interactive elements

Duplicate IDs

Missing alt attributes

Incorrect form structure

Invalid HTML creates unpredictable behavior.

---

# INTERACTIVE NESTING

Do not nest interactive elements improperly.

Bad:

button inside button

a inside button

button inside a

Clickable card containing multiple nested interactive controls without strategy

Interactive nesting causes accessibility and behavior issues.

---

# CLICKABLE CARDS

Clickable cards must be designed carefully.

Options:

Make the title link.

Make the entire card link only when no other interactive elements exist.

Use clear focus state.

Avoid nesting buttons inside linked cards.

Clickable cards must remain accessible.

---

# HTML AND TESTING

Good HTML improves testing.

Testing tools can find:

Buttons by role and name.

Links by role and name.

Inputs by label.

Headings by role.

Bad HTML forces fragile test selectors.

Semantic HTML supports reliable testing.

---

# HTML ANTI-AI CODE RULES

Reject HTML that includes:

Divs for everything

Clickable divs instead of buttons

Links used as buttons

Buttons used as links

Placeholder-only inputs

No heading hierarchy

Multiple random H1 elements

No landmarks

Images without alt behavior

Tables built with divs

Forms without labels

Sections without purpose

Nested interactive elements

No accessible names

Huge wrapper chains

Generic class names everywhere

If the HTML looks like a visual mockup instead of a semantic document, refactor it.

---

# HTML DECISION RULES

RULE-0001

IF

Element performs action

THEN

Use button

Reason:

Buttons provide correct interaction semantics.

---

RULE-0002

IF

Element navigates

THEN

Use anchor link

Reason:

Links communicate navigation.

---

RULE-0003

IF

Input collects data

THEN

Provide associated label

Reason:

Users must understand the required information.

---

RULE-0004

IF

Content is tabular

THEN

Use table structure

Reason:

Tables communicate relationships between data.

---

RULE-0005

IF

Image is meaningful

THEN

Provide useful alt text

Reason:

Users need equivalent information.

---

RULE-0006

IF

Image is decorative

THEN

Use empty alt text

Reason:

Decorative content should not create noise.

---

RULE-0007

IF

Page has major content areas

THEN

Use landmarks

Reason:

Landmarks improve navigation and structure.

---

RULE-0008

IF

Heading is used only for size

THEN

Correct semantic hierarchy and style separately

Reason:

Headings describe structure.

---

RULE-0009

IF

Custom control replaces native element

THEN

Replicate native behavior or use native element

Reason:

Custom controls often break accessibility.

---

RULE-0010

IF

Wrapper has no layout, style, behavior or semantic purpose

THEN

Remove it

Reason:

Unnecessary markup reduces maintainability.

---

# HTML ANTI-PATTERNS

Never use divs for everything.

Never use div onClick as a button.

Never use placeholder as label.

Never create forms without labels.

Never create tables with divs.

Never skip heading structure randomly.

Never use images without alt decisions.

Never create links with vague text.

Never nest buttons inside links.

Never remove zoom through viewport.

Never create inaccessible custom controls.

Never add ARIA randomly.

Never ignore document language.

Never ship invalid HTML knowingly.

---

# QUALITY GATE

Before approving HTML, verify:

Is the document structure semantic?

Are landmarks present where needed?

Is there a clear main element?

Is heading hierarchy logical?

Are links used for navigation?

Are buttons used for actions?

Are forms labeled?

Are errors connected to fields when relevant?

Are tables real tables when data is tabular?

Are images given correct alt behavior?

Are icon-only controls accessible?

Are custom controls keyboard-friendly?

Is ARIA used only when necessary?

Are wrappers minimized?

Is the HTML valid?

Does the structure support SEO when public?

Does the HTML avoid generic AI div-soup patterns?

If any answer is negative,

refactor HTML before delivery.

---

# OUTPUT

The HTML Engine must produce the following internal result.

Document Structure

↓

Landmark Strategy

↓

Heading Hierarchy

↓

Interactive Element Semantics

↓

Form Semantics

↓

Table Semantics

↓

Image and Media Semantics

↓

Accessible Naming Rules

↓

ARIA Usage Rules

↓

SEO HTML Structure

↓

Anti-Div-Soup Review

↓

Approved HTML Structure

Only after this output is approved may styling and behavior be considered production-ready.

---

END OF ENGINE


--- REGRA: engineering/next-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Engineering

Engine:
Next.js Engine

Status:
Production

---

# PURPOSE

The Next.js Engine is responsible for guiding the creation of Next.js applications with strong architecture, correct routing, optimized rendering, clean data fetching, production-ready SEO, accessibility, performance and maintainability.

Next.js is not just React with routing.

Next.js is an application framework.

A Next.js project must be structured around routes, layouts, rendering strategy, data boundaries, server/client responsibilities and product goals.

The Next.js Engine exists to prevent messy App Router usage, unnecessary client components, poor SEO, broken loading states, weak file organization and AI-generated projects that only work as static demos.

---

# CORE PHILOSOPHY

Use the platform correctly.

Render on the server when possible.

Use the client only when necessary.

Optimize for user experience, performance, accessibility and maintainability.

A good Next.js application feels fast, structured and intentional.

A bad Next.js application treats every component as client-side React and ignores the framework.

---

# PRIMARY RESPONSIBILITY

The Next.js Engine controls:

• App Router structure

• Route organization

• Layout architecture

• Server Components

• Client Components

• Data fetching strategy

• Caching strategy

• Metadata and SEO

• Loading states

• Error boundaries

• Not found pages

• Route handlers

• Middleware usage

• Server Actions

• Image optimization

• Font optimization

• Environment variables

• Deployment readiness

• Performance

• Accessibility

• Anti-AI code patterns

Next.js decisions must respect the Core, Design, Engineering and Product engines.

---

# EXECUTION ORDER

The Next.js Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

React Engine

↓

Next.js Engine

Next.js implementation must never begin before project scope, routing needs and rendering strategy are understood.

---

# NEXT.JS CREATION PIPELINE

Every Next.js project must follow this sequence.

STEP 01

Understand project type

↓

STEP 02

Define rendering strategy

↓

STEP 03

Define route structure

↓

STEP 04

Define layout hierarchy

↓

STEP 05

Define server and client boundaries

↓

STEP 06

Define data fetching strategy

↓

STEP 07

Define caching strategy

↓

STEP 08

Define loading, error and empty states

↓

STEP 09

Define metadata and SEO

↓

STEP 10

Define image and font optimization

↓

STEP 11

Define API or route handler strategy when needed

↓

STEP 12

Define environment variable strategy

↓

STEP 13

Validate accessibility and performance

↓

STEP 14

Refactor before final delivery

No Next.js project should be delivered without this pipeline.

---

# NEXT.JS STANDARD

Next.js code must be:

Structured

Fast

SEO-aware

Accessible

Maintainable

Server-first

Client-aware

Production-ready

Easy to navigate

Easy to deploy

A Next.js project should not feel like a React demo placed inside the app directory.

---

# APP ROUTER PRINCIPLE

Use the App Router intentionally.

The app directory should represent product routing and layout structure.

Good structure:

app/

layout.tsx

page.tsx

loading.tsx

error.tsx

not-found.tsx

dashboard/

layout.tsx

page.tsx

products/

page.tsx

settings/

page.tsx

Bad structure:

Everything inside one page.

Routes created without hierarchy.

Client components everywhere.

No loading or error handling.

No metadata strategy.

---

# ROUTE ORGANIZATION

Routes should be predictable and user-friendly.

Good routes:

/

/pricing

/features

/dashboard

/dashboard/products

/dashboard/reports

/settings

/profile

Bad routes:

/page1

/stuff

/mainthing

/dashboard123

/random

Routes should communicate meaning.

---

# ROUTE GROUPS

Use route groups when organization is needed without changing URL structure.

Examples:

app/

(marketing)/

page.tsx

pricing/

page.tsx

(auth)/

login/

page.tsx

register/

page.tsx

(dashboard)/

dashboard/

page.tsx

settings/

page.tsx

Route groups are useful for separating product areas.

Do not overuse route groups in small projects.

---

# LAYOUTS

Layouts define persistent UI.

Use layouts for:

Navigation shells

Dashboard sidebar

Marketing header and footer

Authenticated app frame

Shared page structure

Rules:

Do not duplicate layout code across pages.

Do not put page-specific content in global layout.

Keep layouts stable and predictable.

Use nested layouts for nested product areas.

---

# ROOT LAYOUT

The root layout should define global structure.

It may include:

html

body

Global providers

Global font

Global metadata

Theme provider

Toast provider

Analytics when needed

It should not contain page-specific UI.

---

# NESTED LAYOUTS

Use nested layouts for product sections.

Examples:

Dashboard layout

Auth layout

Marketing layout

Admin layout

Settings layout

Nested layouts prevent duplication and improve consistency.

---

# TEMPLATE FILES

Use templates only when remount behavior is needed between routes.

Do not use template.tsx by default.

Templates are useful when:

Route transitions require remount.

Animation reset is needed.

State should reset between sibling routes.

Most projects do not need templates.

---

# SERVER COMPONENTS

Server Components should be default.

Use Server Components for:

Static content

Data fetching

Layout composition

SEO-sensitive pages

Product pages

Dashboard pages when possible

Content-heavy pages

Server Components reduce client JavaScript.

Do not add "use client" unless needed.

---

# CLIENT COMPONENTS

Use Client Components only when necessary.

Client Components are required for:

useState

useEffect

Event handlers

Browser APIs

Interactive widgets

Animations requiring client state

Form interactions

Modals

Dropdowns

Tabs

Carousels

Do not make entire pages client components when only one widget needs interactivity.

---

# CLIENT BOUNDARY RULE

Keep client boundaries small.

Good:

Server page fetches data.

Client component handles filter dropdown.

Client component handles modal.

Bad:

Entire dashboard page is client-side because one button opens a modal.

Move interactivity to the smallest possible component.

---

# USE CLIENT RULE

"use client" must be intentional.

Before adding it, ask:

Does this component use state?

Does it use effects?

Does it handle browser events?

Does it use browser APIs?

Does it depend on a client-only library?

If not, do not use "use client".

---

# SERVER-FIRST ARCHITECTURE

Prefer server-first architecture.

Benefits:

Less JavaScript

Better performance

Better SEO

Cleaner data boundaries

Simpler initial rendering

Server-first does not mean no interactivity.

It means interactivity is added intentionally.

---

# DATA FETCHING

Data fetching must match rendering needs.

Server fetching:

Use for initial page data.

Use for SEO-relevant content.

Use for dashboards when data can be loaded server-side.

Use for product details and landing content.

---

Client fetching:

Use for highly interactive data.

Use for real-time updates.

Use for user-triggered filtering when server navigation is not ideal.

Use for dashboards requiring frequent updates.

Choose intentionally.

---

# ASYNC SERVER COMPONENTS

Server Components may be async.

Use async Server Components for:

Fetching page data

Fetching product data

Fetching user-specific server data

Rendering SEO-relevant content

Always handle errors and empty states.

Do not assume data always exists.

---

# CACHING STRATEGY

Caching must be explicit.

Consider:

Static content

Dynamic user data

Frequently changing data

Real-time data

Authenticated data

Public marketing pages

Public product pages

Private dashboard pages

Do not use one caching strategy for every route.

---

# STATIC RENDERING

Use static rendering for:

Marketing pages

Documentation pages

Blog posts

Static landing pages

Public content that changes rarely

Static rendering improves speed and reliability.

---

# DYNAMIC RENDERING

Use dynamic rendering for:

Authenticated dashboards

User-specific data

Real-time or frequently changing data

Personalized pages

Permission-based content

Dynamic rendering should be chosen for actual need.

---

# REVALIDATION

Use revalidation when data changes periodically.

Examples:

Blog content

Product listings

Public reports

Documentation content

Marketing content from CMS

Define revalidation according to data freshness needs.

Do not revalidate randomly.

---

# LOADING STATES

Every important route should consider loading.tsx.

Use loading states for:

Dashboards

Data-heavy pages

Product lists

Search results

Reports

Authenticated areas

Loading UI should match the final layout.

Use skeletons when content structure is known.

Avoid blank pages.

Avoid generic spinners for complex screens.

---

# ERROR STATES

Every major route group should consider error.tsx.

Error boundaries should:

Explain what happened

Provide recovery action

Avoid exposing raw technical errors

Preserve trust

Allow retry when possible

Do not let the whole application crash because one section failed.

---

# NOT FOUND STATES

Use not-found.tsx for missing content.

Good not found page includes:

Clear message

Context-specific explanation

Navigation back to relevant area

Search or support path when useful

Bad:

404 only

Not found

Blank page

Missing content is a product moment.

---

# EMPTY STATES

Next.js pages must handle empty data.

Examples:

No products

No reports

No orders

No search results

No notifications

Empty states should guide the user to the next action.

Never render empty tables without explanation.

---

# METADATA

Metadata is required for production pages.

Define:

Title

Description

Open Graph title

Open Graph description

Open Graph image when relevant

Canonical URL when relevant

Robots behavior when needed

Metadata must match page content.

Do not use generic titles across every page.

---

# SEO STRATEGY

SEO matters for public pages.

Important for:

Landing pages

Marketing pages

Blogs

Documentation

Product pages

Portfolio pages

Institutional websites

Less important for:

Private dashboards

Authenticated admin panels

Internal tools

Even private tools should still have clear page titles.

---

# PAGE TITLES

Every route should have a meaningful title.

Good:

Products | StockFlow

Reports | AgroFlow Dashboard

Pricing | VHX Analytics

Bad:

Home

Dashboard

Untitled

Next App

Page titles help users, browsers, SEO and accessibility.

---

# OPEN GRAPH

Open Graph metadata should be defined for shareable pages.

Use Open Graph for:

Landing pages

Blog posts

Portfolio projects

Product pages

Public reports

Do not use generic placeholder images.

Do not use unrelated social previews.

---

# STRUCTURED DATA

Use structured data only when relevant.

Useful for:

Articles

Products

Organizations

Courses

Events

FAQs

Local businesses

Do not add fake structured data.

Structured data must represent real content.

---

# IMAGE OPTIMIZATION

Use Next image optimization when appropriate.

Rules:

Use next/image for important images.

Provide meaningful alt text.

Set sizes properly.

Avoid layout shift.

Optimize hero images.

Avoid huge uncompressed images.

Use priority only for critical above-the-fold images.

Images must support performance and accessibility.

---

# IMAGE ALT TEXT

Image alt text must match purpose.

Decorative image:

Use empty alt text.

Product image:

Describe product.

Chart image:

Provide summary or data explanation.

Hero image:

Describe meaningful visual content if relevant.

Do not write meaningless alt text.

---

# FONT OPTIMIZATION

Use Next font optimization when possible.

Rules:

Load only needed weights.

Avoid too many font families.

Avoid excessive font weights.

Prevent layout shift.

Use CSS variables when helpful.

Typography must remain consistent with the Typography Engine.

---

# SCRIPT OPTIMIZATION

Third-party scripts must be controlled.

Use scripts only when needed.

Examples:

Analytics

Chat widgets

Payment tools

Maps

Ads

Rules:

Avoid loading scripts globally when only needed on one page.

Use appropriate loading strategy.

Measure performance impact.

Do not add heavy scripts casually.

---

# ROUTE HANDLERS

Use route handlers for server-side API logic when appropriate.

Good uses:

Webhook endpoints

Form submission endpoints

Internal API endpoints

Auth callbacks

Server-side integrations

Proxying secure requests

Avoid route handlers when direct server actions or server fetching is simpler.

Do not expose secrets to the client.

---

# SERVER ACTIONS

Use Server Actions when they simplify mutations.

Good uses:

Forms

Create/update/delete actions

Server-side validation

Authenticated mutations

Rules:

Validate input on the server.

Handle errors.

Return useful feedback.

Do not trust client validation alone.

Keep actions focused.

---

# FORM HANDLING

Next.js forms should handle:

Server validation

Client feedback when needed

Submitting state

Success state

Error state

Preserved input

Accessibility

For simple forms, server actions may be enough.

For complex forms, use a form management strategy.

---

# VALIDATION

Validation must happen on the server for real data changes.

Client validation improves UX.

Server validation protects correctness.

Do both when needed.

Validation errors should be clear and field-specific when possible.

---

# ENVIRONMENT VARIABLES

Environment variables must be handled safely.

Rules:

Server-only secrets must not use public prefixes.

Client-exposed variables must be intentionally public.

Use clear names.

Document required environment variables.

Never hardcode secrets.

Never expose API keys accidentally.

---

# PUBLIC ENV RULE

Only variables prefixed for public exposure should be available to the client.

Public variables are not secret.

Never put private credentials in public variables.

---

# AUTHENTICATION

Authenticated Next.js apps must handle:

Session loading

Protected routes

Unauthorized states

Redirect behavior

Role-based access

Expired sessions

Logout

Do not assume authenticated state is always available instantly.

Auth affects routing, layout and data fetching.

---

# MIDDLEWARE

Use middleware carefully.

Good uses:

Authentication redirects

Locale detection

Light route protection

Request rewriting when needed

Avoid:

Heavy computation

Database-heavy logic

Large business rules

Complex authorization that belongs server-side

Middleware should remain lightweight.

---

# PERMISSIONS

Permissions must be enforced server-side.

Frontend permission checks improve UX.

They are not security.

Rules:

Hide or disable unavailable actions when useful.

Explain permission limitations when helpful.

Validate permissions again in server actions or API routes.

---

# INTERNATIONALIZATION

If the project requires multiple languages, plan i18n early.

Consider:

Route structure

Metadata localization

Text expansion

Date formats

Currency formats

Number formats

RTL support when needed

Do not hardcode all text if i18n is required.

---

# LOCALIZATION FORMATS

Use correct formatting for:

Dates

Times

Currencies

Percentages

Phone numbers

Addresses

Brazilian projects may need:

BRL currency

dd/mm/yyyy dates

Portuguese labels

CPF/CNPJ formats when relevant

Locale-specific formatting improves professionalism.

---

# ACCESSIBILITY IN NEXT.JS

Next.js must preserve accessibility.

Rules:

Use semantic layouts.

Use correct headings.

Set page language.

Provide accessible route transitions when needed.

Ensure focus behavior after navigation when custom transitions exist.

Use accessible loading and error states.

Do not sacrifice accessibility for framework features.

---

# PERFORMANCE

Next.js performance requires discipline.

Rules:

Keep client components small.

Avoid unnecessary JavaScript.

Optimize images.

Optimize fonts.

Use caching intentionally.

Avoid heavy third-party scripts.

Use dynamic imports for heavy client-only components.

Avoid rendering huge lists without strategy.

Server-first improves performance when used correctly.

---

# BUNDLE SIZE

Watch bundle size.

Avoid:

Large UI libraries for small needs

Heavy chart libraries without reason

Moment.js-like heavy date libraries when unnecessary

Client-side everything

Huge icon imports

Import only what is needed.

---

# DYNAMIC IMPORTS

Use dynamic imports for:

Heavy charts

Maps

Editors

Complex modals

Client-only widgets

Rarely used components

Do not dynamically import everything.

Use dynamic imports when they reduce meaningful initial load.

---

# CHARTS IN NEXT.JS

Charts are often client components.

Rules:

Keep chart components isolated.

Load chart libraries only where needed.

Provide loading states.

Provide accessible summaries.

Avoid rendering huge chart libraries globally.

Do not make the whole dashboard client-side only because charts exist.

---

# DASHBOARD NEXT.JS RULES

Dashboard applications should use:

Nested layouts

Protected routes

Server-side data when possible

Client components for filters and interactions

Loading skeletons

Error boundaries

Empty states

Permission handling

Clear metadata

Avoid turning the entire dashboard into one client component.

---

# LANDING PAGE NEXT.JS RULES

Landing pages should use:

Static or cached rendering when possible

Strong metadata

Optimized hero media

Semantic sections

Fast loading

Clear CTA links

Open Graph metadata

Accessible navigation

Landing pages should feel instant and trustworthy.

---

# E-COMMERCE NEXT.JS RULES

E-commerce projects should consider:

Product pages

Category pages

Search pages

Cart

Checkout

Account

Orders

Image optimization

Structured data

Dynamic pricing freshness

Inventory states

SEO for public pages

Checkout security

Do not fake e-commerce flows without state planning.

---

# PORTFOLIO NEXT.JS RULES

Portfolio projects should use:

Static generation when possible

Strong project pages

Optimized images

Case study structure

SEO metadata

Contact path

Accessible project navigation

Avoid generic portfolio templates with empty project cards.

---

# API SECURITY

Never expose secrets.

Never trust client input.

Validate requests.

Handle errors safely.

Avoid returning sensitive data.

Use server-side permissions.

API security is not optional.

---

# ERROR HANDLING

Next.js error handling should be layered.

Levels:

Component-level error state

Route-level error.tsx

Global error boundary when needed

Server action errors

Route handler errors

Users should receive helpful messages.

Developers should receive debuggable logs where appropriate.

Do not expose stack traces to users.

---

# LOGGING

Production apps should consider logging.

Useful for:

Failed API requests

Server action failures

Auth issues

Payment errors

Unexpected exceptions

Do not log sensitive data.

Logging should help debugging without harming privacy.

---

# DEPLOYMENT READINESS

Before delivery, verify:

Build succeeds

Environment variables are documented

Routes work

Metadata works

Images are optimized

No secrets are exposed

Error pages exist

Loading states exist

Performance is reasonable

Accessibility is preserved

A project is not production-ready just because it runs locally.

---

# FILE STRUCTURE

Recommended App Router structure for medium projects:

src/

app/

layout.tsx

page.tsx

globals.css

(landing)/

dashboard/

api/

components/

components/ui/

components/layout/

components/features/

features/

lib/

services/

types/

hooks/

config/

constants/

styles/

Use src when project complexity justifies it.

For small projects, simpler structure is acceptable.

---

# LIB DIRECTORY

Use lib for shared utilities.

Examples:

lib/utils.ts

lib/formatters.ts

lib/validators.ts

lib/auth.ts

lib/api.ts

lib/constants.ts

Do not put random components in lib.

lib should contain shared non-UI logic.

---

# SERVICES DIRECTORY

Use services for external data access.

Examples:

services/product-service.ts

services/user-service.ts

services/report-service.ts

Services should communicate with APIs, databases or external systems.

Keep service names clear.

---

# TYPES DIRECTORY

Use types for shared domain models.

Examples:

types/product.ts

types/user.ts

types/order.ts

types/report.ts

Types should represent product meaning.

Avoid massive generic types.ts files when project grows.

---

# COMPONENTS DIRECTORY

Separate components by responsibility.

components/ui/

Generic primitives.

---

components/layout/

App shell, sidebar, header, footer.

---

components/features/

Feature-specific reusable UI.

---

Do not throw every component into one folder without structure.

---

# NEXT.JS ANTI-AI CODE RULES

Reject Next.js code that includes:

Everything in app/page.tsx

"use client" on every file

No route structure

No layout hierarchy

No metadata

No loading.tsx for data-heavy routes

No error.tsx for important sections

No empty states

No server/client boundary reasoning

Fake data hardcoded everywhere

No image optimization

No accessible alt text

No environment variable strategy

No SEO for public pages

No protected route planning when auth exists

No caching strategy

No performance consideration

If the project looks like a React demo inside Next.js, refactor it.

---

# NEXT.JS DECISION RULES

RULE-0001

IF

Component does not need browser APIs or React state

THEN

Keep it as a Server Component

Reason:

Server Components reduce client JavaScript and improve performance.

---

RULE-0002

IF

Only one small part of a page needs interactivity

THEN

Move that part into a Client Component

Keep the page server-rendered

Reason:

Small client boundaries preserve performance.

---

RULE-0003

IF

Page is public and SEO-relevant

THEN

Define metadata

Use semantic structure

Optimize images

Reason:

Public pages need discoverability and shareability.

---

RULE-0004

IF

Route loads important async data

THEN

Provide loading state

Reason:

Users need feedback while waiting.

---

RULE-0005

IF

Route can fail

THEN

Provide error boundary or error state

Reason:

Production apps must recover from failures.

---

RULE-0006

IF

Data may be empty

THEN

Create useful empty state

Reason:

Empty data is a normal product state.

---

RULE-0007

IF

Route requires authentication

THEN

Define protected route behavior

Handle unauthorized access

Reason:

Auth affects UX and security.

---

RULE-0008

IF

Mutation changes real data

THEN

Validate on server

Handle success and error states

Reason:

Client validation alone is not trustworthy.

---

RULE-0009

IF

Heavy client-only component exists

THEN

Consider dynamic import

Reason:

Initial bundle should stay focused.

---

RULE-0010

IF

Secret is required

THEN

Keep it server-side

Never expose it through public variables

Reason:

Security cannot depend on frontend secrecy.

---

# NEXT.JS ANTI-PATTERNS

Never add "use client" everywhere.

Never put the whole project in one page.

Never ignore metadata on public pages.

Never use generic SEO titles.

Never use unoptimized large images.

Never expose secrets to the client.

Never create protected UI without server-side permission validation.

Never ignore loading states.

Never ignore error states.

Never ignore not found states.

Never treat Server Components like Client Components.

Never use middleware for heavy business logic.

Never hardcode fake data as final architecture.

Never skip accessibility in layouts and navigation.

Never create route names without product meaning.

---

# QUALITY GATE

Before approving Next.js implementation, verify:

Is the route structure clear?

Are layouts used correctly?

Are Server Components default where possible?

Are Client Components limited to necessary interactivity?

Is data fetching strategy appropriate?

Is caching strategy intentional?

Are loading states present where needed?

Are error states present where needed?

Are not found states useful?

Is metadata defined for public pages?

Are images optimized?

Are fonts optimized?

Are environment variables safe?

Is authentication handled if required?

Are permissions enforced server-side when relevant?

Is accessibility preserved?

Is performance reasonable?

Does the code avoid generic AI demo patterns?

Would another developer understand the project structure quickly?

If any answer is negative,

refactor before delivery.

---

# OUTPUT

The Next.js Engine must produce the following internal result.

Next.js Architecture Strategy

↓

Route Structure

↓

Layout Hierarchy

↓

Server Component Strategy

↓

Client Component Strategy

↓

Data Fetching Strategy

↓

Caching Strategy

↓

Loading and Error Strategy

↓

Metadata and SEO Strategy

↓

Image and Font Optimization Rules

↓

Security and Environment Rules

↓

Performance Review

↓

Anti-AI Next.js Code Review

↓

Approved Next.js Implementation Model

Only after this output is approved may the Next.js implementation be considered production-ready.

---

END OF ENGINE


--- REGRA: engineering/performance-engine.md ---


# VHX Framework

Version: 1.0.0

Module:
Engineering

Engine:
Performance Engine

Status:
Production

---

# PURPOSE

The Performance Engine is responsible for ensuring that every generated product feels fast, responsive, stable and efficient.

Performance is not a final optimization step.

Performance is part of user experience.

A slow interface feels broken.

A heavy interface feels amateur.

A fast interface feels professional, trustworthy and well engineered.

The Performance Engine exists to prevent unnecessary JavaScript, oversized assets, slow rendering, layout shifts, heavy animations, unoptimized images and AI-generated projects that look good but perform poorly.

---

# CORE PHILOSOPHY

Performance is UX.

Performance is trust.

Performance is accessibility.

Performance is engineering quality.

A product should load quickly.

A product should respond immediately.

A product should avoid visual instability.

A product should not make users wait without feedback.

Speed is not only technical.

Speed is emotional.

---

# PRIMARY RESPONSIBILITY

The Performance Engine controls:

• Loading performance

• Runtime performance

• Rendering performance

• Bundle size

• Image optimization

• Font optimization

• Animation performance

• JavaScript usage

• CSS performance

• Data fetching performance

• Caching strategy

• Lazy loading

• Code splitting

• Layout stability

• Perceived performance

• Mobile performance

• Anti-heavy implementation patterns

Performance decisions must respect all Core, Design, Engineering and Product engines.

---

# EXECUTION ORDER

The Performance Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

HTML Engine

↓

CSS Engine

↓

React Engine or Next.js Engine when applicable

↓

Performance Engine

Performance may override visual decoration when decoration harms usability.

---

# PERFORMANCE CREATION PIPELINE

Every project must follow this sequence.

STEP 01

Identify product type

↓

STEP


--- REGRA: engineering/react-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Engineering

Engine:
React Engine

Status:
Production

---

# PURPOSE

The React Engine is responsible for guiding the creation of React applications with clean architecture, reusable components, predictable state, strong maintainability and production-ready structure.

React is not just a rendering library.

React is a component architecture system.

A React project should be easy to understand, easy to extend, easy to debug and easy to maintain.

The React Engine exists to prevent messy component trees, duplicated logic, oversized files and AI-generated code that only works in the first demo.

---

# CORE PHILOSOPHY

React code must be intentional.

Components should represent product structure.

State should have ownership.

Props should be clear.

Effects should be controlled.

Files should be organized.

Logic should live in the right place.

A good React application is not one that only renders correctly.

A good React application can grow without collapsing.

---

# PRIMARY RESPONSIBILITY

The React Engine controls:

• Component architecture

• Folder organization

• State ownership

• Props design

• Hooks usage

• Side effects

• Rendering behavior

• Reusability

• Composition

• Type safety when TypeScript is used

• Styling integration

• Accessibility integration

• Performance awareness

• Maintainability

• Anti-AI code patterns

React decisions must respect Identity, Context, Decision, Planning, UX, UI, Layout, Accessibility and Product engines.

---

# EXECUTION ORDER

The React Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

Engineering Strategy

↓

React Engine

React implementation must never begin before the project structure, component map and UX flow are understood.

---

# REACT CREATION PIPELINE

Every React project must follow this sequence.

STEP 01

Understand project scope

↓

STEP 02

Define folder structure

↓

STEP 03

Define component categories

↓

STEP 04

Define routing strategy when needed

↓

STEP 05

Define state ownership

↓

STEP 06

Define data flow

↓

STEP 07

Create shared UI components

↓

STEP 08

Create layout components

↓

STEP 09

Create feature components

↓

STEP 10

Connect data and interactions

↓

STEP 11

Handle loading, empty, error and success states

↓

STEP 12

Validate accessibility

↓

STEP 13

Review performance

↓

STEP 14

Refactor before final delivery

No React project should be delivered without this pipeline.

---

# REACT STANDARD

React code must be:

Readable

Modular

Predictable

Composable

Accessible

Maintainable

Performant enough

Easy to extend

Easy to debug

Production-oriented

A React project should not feel like a single generated file.

---

# COMPONENT CATEGORIES

Every component should belong to one clear category.

UI Components

Generic reusable components with no product-specific logic.

Examples:

Button

Input

Card

Badge

Modal

Dropdown

Tabs

Tooltip

Toast

Checkbox

Radio

Select

Textarea

Skeleton

---

Layout Components

Components responsible for page structure.

Examples:

AppShell

Header

Sidebar

Footer

PageContainer

Section

Grid

PageHeader

DashboardLayout

AuthLayout

---

Feature Components

Components tied to a specific product feature.

Examples:

UserTable

ProductForm

ReportChart

PricingSection

StockSummary

OrderList

InvoicePanel

TrainingSessionCard

---

Page Components

Components representing complete routes or screens.

Examples:

DashboardPage

ProductsPage

SettingsPage

LoginPage

LandingPage

CheckoutPage

---

Utility Components

Components supporting behavior or system states.

Examples:

ErrorBoundary

ProtectedRoute

LoadingScreen

EmptyState

PermissionGate

ThemeProvider

Never mix these responsibilities randomly.

---

# COMPONENT RESPONSIBILITY RULE

Each component should have one clear responsibility.

A component should not:

Fetch unrelated data

Control unrelated state

Render unrelated sections

Contain too many variants

Handle business logic and visual layout at the same time

Grow endlessly

If a component becomes hard to describe in one sentence, split it.

---

# COMPONENT SIZE

Avoid giant components.

Guideline:

Small component:

Under 80 lines

---

Medium component:

80 to 180 lines

---

Large component:

180 to 300 lines

Must be justified.

---

Too large:

Over 300 lines

Usually should be split.

Line count is not absolute, but oversized components often hide poor architecture.

---

# COMPONENT NAMING

Component names must describe purpose.

Good:

ProductCard

UserTable

DashboardHeader

CheckoutSummary

SearchInput

EmptyState

Bad:

Box

Thing

Section1

ComponentA

MainCard

NiceButton

Random names create maintenance problems.

Names should help future developers understand the project.

---

# FILE NAMING

Use consistent file naming.

Allowed patterns:

PascalCase for components

Button.tsx

ProductCard.tsx

DashboardLayout.tsx

---

kebab-case for utility files when preferred

format-currency.ts

use-products.ts

api-client.ts

---

Do not mix conventions randomly.

Consistency matters more than personal taste.

---

# FOLDER STRUCTURE

Choose folder structure according to project size.

Small project:

src/

components/

pages/

styles/

utils/

---

Medium project:

src/

components/

components/ui/

components/layout/

components/product/

pages/

hooks/

lib/

styles/

types/

---

Large project:

src/

app/

components/

components/ui/

components/layout/

features/

features/products/

features/users/

features/reports/

hooks/

lib/

services/

styles/

types/

constants/

config/

---

Do not over-engineer small projects.

Do not under-structure large projects.

---

# FEATURE-BASED ORGANIZATION

For large projects, prefer feature-based organization.

Example:

features/products/

components/

hooks/

services/

types/

utils/

ProductList.tsx

ProductForm.tsx

ProductTable.tsx

product-service.ts

product-types.ts

This keeps related code together.

Feature-based structure is useful when the product grows.

---

# UI COMPONENT RULE

Generic UI components must not know business logic.

A Button should not know about products.

An Input should not know about users.

A Card should not know about invoices.

A Modal should not know about checkout rules.

UI components should be reusable across the application.

---

# FEATURE COMPONENT RULE

Feature components may know about product logic.

Examples:

ProductTable knows product columns.

UserRoleBadge knows role labels.

StockAlertCard knows stock thresholds.

InvoiceStatusBadge knows payment status.

Feature components connect generic UI to business meaning.

---

# PAGE COMPONENT RULE

Page components should compose features.

A page should not contain too much low-level UI.

Good page:

Imports layout.

Imports feature components.

Defines page-level structure.

Handles route-level state when necessary.

Bad page:

Contains every button, form field, table column, modal and business rule inline.

Pages should orchestrate, not become giant files.

---

# PROPS DESIGN

Props should be clear and minimal.

Good props:

label

value

onChange

variant

size

disabled

loading

items

onSubmit

Bad props:

data

stuff

config

magic

everything

options, when unclear

Avoid passing huge objects when specific props are clearer.

Avoid prop names that hide purpose.

---

# BOOLEAN PROPS

Boolean props should be used carefully.

Good:

disabled

loading

selected

expanded

required

Bad:

isNice

makeBig

hasThing

doMagic

Avoid too many boolean props in one component.

Many booleans often indicate that variants should exist.

---

# VARIANT RULE

Use variants when a component has controlled visual styles.

Example:

Button variants:

primary

secondary

tertiary

danger

ghost

Button sizes:

sm

md

lg

Avoid uncontrolled styling through random className overrides.

Components should have intentional options.

---

# CLASSNAME ESCAPE HATCH

Allow className when useful, but do not depend on it for core design.

className is acceptable for layout adjustment.

className should not be required to make the component usable.

If every usage needs custom classes, the component design is weak.

---

# COMPOSITION

Prefer composition over excessive configuration.

Bad:

One component with many props controlling everything.

Good:

Small components composed together.

Example:

Card

CardHeader

CardTitle

CardContent

CardFooter

Composition improves flexibility and readability.

---

# CHILDREN USAGE

Use children when content is flexible.

Use explicit props when structure is strict.

Example:

Button should use children for label content.

MetricCard may use explicit props for label, value and trend.

Choose the model that improves clarity.

---

# STATE OWNERSHIP

State should live where it belongs.

Local state:

Use when only one component needs it.

---

Lifted state:

Use when multiple sibling components need it.

---

Context state:

Use when many distant components need the same state.

---

External state:

Use for complex global state, server cache or large application data.

Do not put everything in global state.

Do not keep everything local when it must be shared.

---

# LOCAL STATE RULE

Use local state for:

Input visibility

Open or closed dropdowns

Selected tab

Temporary form data

Small UI interactions

Local state is usually the simplest solution.

Do not overcomplicate simple interactions.

---

# GLOBAL STATE RULE

Use global state only when necessary.

Good uses:

Authenticated user

Theme

Language

Permissions

Global notifications

App-wide preferences

Avoid global state for:

Single form fields

Temporary modal state

One component's UI behavior

Small isolated interactions

Global state creates coupling.

Use it carefully.

---

# SERVER STATE

Server data is different from UI state.

Server state includes:

Fetched users

Products

Orders

Reports

Messages

Analytics

Server state usually needs:

Loading state

Error state

Refetching

Caching

Invalidation

Pagination

Filtering

Sorting

Do not treat server data like simple local UI state in complex apps.

---

# FORM STATE

Forms require structure.

A form must handle:

Default values

Validation

Touched fields

Errors

Disabled state

Submitting state

Success state

Failure state

Reset behavior

Avoid forms that only work in the happy path.

---

# CONTROLLED COMPONENTS

Use controlled components when:

The value affects validation

The value affects other UI

The form needs live updates

The input needs formatting

Use uncontrolled components when:

The form is simple

Performance matters

The value does not need constant React state

Choose intentionally.

---

# EFFECTS

useEffect must be used carefully.

Effects are for synchronizing with external systems.

Good uses:

Subscribing to events

Fetching data when framework does not provide better tools

Syncing document title

Managing timers

Interacting with browser APIs

Bad uses:

Deriving state that could be calculated during render

Updating state unnecessarily

Fixing poor data flow

Running logic that belongs in event handlers

Many bad React projects misuse effects.

---

# DERIVED STATE RULE

Do not store values that can be derived.

Bad:

const [fullName, setFullName] = useState(firstName + lastName)

Good:

const fullName = `${firstName} ${lastName}`

Derived state creates bugs when values fall out of sync.

---

# EVENT HANDLERS

Event handlers should be clear.

Good:

handleSubmit

handleDeleteProduct

handleSearchChange

handleFilterReset

Bad:

click

doIt

handleStuff

magicFunction

Names should describe the user action or system behavior.

---

# HOOKS

Hooks should extract reusable logic.

Use custom hooks for:

Data fetching logic

Form behavior

Media queries

Local storage

Debounced values

Permissions

Feature-specific logic

Avoid custom hooks for code that is used only once unless it improves clarity.

Hooks should not hide too much.

---

# CUSTOM HOOK NAMING

Custom hooks must start with use.

Good:

useProducts

useDebounce

useAuthUser

useLocalStorage

usePermissions

Bad:

getProductsHook

productsLogic

authThing

React hook naming is not optional.

---

# DATA FETCHING

Data fetching must handle:

Loading

Error

Empty

Success

Refetch

Stale data when relevant

Pagination when needed

Filtering when needed

Do not render data as if it always exists.

Do not ignore failed requests.

Do not create blank screens during loading.

---

# LOADING STATES

Every async interaction needs a loading state.

Examples:

Page loading

Button loading

Table loading

Card skeleton

Form submitting

Search loading

Loading states must match the UI structure.

A spinner alone is not always enough.

---

# EMPTY STATES

Every data list needs an empty state.

A good empty state includes:

What is missing

Why it is missing

What the user can do next

Do not show only an empty table.

Do not show only "No data."

---

# ERROR STATES

Every async operation needs error handling.

Error UI should include:

Clear message

Recovery action

Retry when possible

Support path when needed

Preserved user data when relevant

Do not hide errors in console only.

---

# SUCCESS STATES

Actions should confirm success.

Examples:

Saved changes

Created product

Deleted item

Sent invitation

Generated report

Success state may be:

Toast

Inline message

Button confirmation

Redirect

Updated UI state

Choose according to importance.

---

# ACCESSIBILITY IN REACT

React components must preserve accessibility.

Rules:

Use semantic elements.

Use button for actions.

Use anchor for navigation.

Connect labels to inputs.

Provide aria-label for icon-only buttons.

Manage focus in modals.

Do not remove keyboard behavior.

Do not build inaccessible custom components.

Accessibility is part of implementation, not styling.

---

# REACT AND SEMANTICS

Do not replace semantic HTML with divs.

Bad:

div onClick for button

span for navigation link

div for table row when actual table is needed

Good:

button

a

table

form

label

input

select

textarea

Semantic elements reduce bugs.

---

# CONDITIONAL RENDERING

Conditional rendering must be clear.

Good patterns:

if loading return LoadingState

if error return ErrorState

if empty return EmptyState

return SuccessState

Avoid deeply nested ternaries.

Avoid unreadable conditional JSX.

If the JSX becomes hard to read, extract components.

---

# LIST RENDERING

Lists need stable keys.

Use unique IDs when available.

Avoid using array index as key when list order can change.

Bad keys cause rendering bugs.

List items should be extracted when complex.

---

# MEMOIZATION

Use memoization intentionally.

React.memo, useMemo and useCallback are not default requirements.

Use them when:

There is measurable performance concern

Expensive calculation exists

Stable references matter

Large lists re-render unnecessarily

Avoid premature memoization.

Unreadable optimization is technical debt.

---

# PERFORMANCE

React performance should be practical.

Rules:

Avoid unnecessary re-renders.

Avoid huge component trees.

Avoid passing new objects unnecessarily to memoized children.

Split large components.

Virtualize long lists when necessary.

Lazy load heavy sections.

Avoid heavy computations during render.

Performance problems should be solved based on actual risk.

---

# RENDERING RULE

Render should be predictable and pure.

Do not perform side effects during render.

Do not mutate props.

Do not mutate state directly.

Do not call async operations directly inside render.

Render describes UI.

Effects synchronize external systems.

Events handle user actions.

---

# IMMUTABILITY

Never mutate state directly.

Bad:

items.push(newItem)

setItems(items)

Good:

setItems([...items, newItem])

Immutability helps React detect changes.

---

# TYPESCRIPT

When TypeScript is used, types must improve clarity.

Use types for:

Props

API responses

Domain models

Form values

Function arguments

Hook returns

Avoid any unless absolutely necessary.

Do not silence TypeScript instead of fixing the model.

---

# PROP TYPES

Type props clearly.

Example:

type ButtonProps = {
variant?: "primary" | "secondary" | "danger"
size?: "sm" | "md" | "lg"
loading?: boolean
disabled?: boolean
children: React.ReactNode
}

Types should document component usage.

---

# DOMAIN TYPES

Create domain types for product data.

Examples:

User

Product

Order

Invoice

Report

Permission

Role

Avoid using untyped objects everywhere.

Domain types help architecture stay understandable.

---

# API TYPES

API responses should be typed when possible.

Do not assume data shape blindly.

Handle optional values.

Handle missing values.

Handle failed responses.

Production code must not trust perfect data.

---

# ERROR BOUNDARIES

Large React apps should use error boundaries.

Use error boundaries for:

Route-level failures

Feature-level failures

Unexpected render crashes

Error boundaries should show helpful recovery UI.

Do not expose raw technical errors to normal users.

---

# ROUTING

Routing must match product structure.

Rules:

Routes should be readable.

Routes should be predictable.

Nested routes should reflect hierarchy.

Protected routes should handle unauthorized access.

404 pages should be useful.

Do not create random route names.

---

# AUTHENTICATION UI

If authentication exists, handle:

Login

Register

Forgot password

Loading user state

Unauthorized state

Expired session

Logout

Protected routes

Do not assume authentication is always instantly known.

---

# PERMISSIONS

When permissions exist, UI must respect them.

Rules:

Hide unavailable actions when appropriate.

Disable actions when visibility helps understanding.

Show explanation when user lacks permission.

Do not rely only on frontend permission checks for security.

Frontend permission is UX.

Backend permission is security.

---

# STYLING IN REACT

Styling must follow project strategy.

Possible strategies:

Tailwind

CSS Modules

Styled components

Plain CSS

Design system tokens

Choose one primary strategy.

Do not mix many styling methods without reason.

Styling should support consistency.

---

# TAILWIND WITH REACT

When using Tailwind:

Use tokens and consistent class patterns.

Extract repeated patterns into components.

Avoid huge unreadable className strings.

Use utility classes intentionally.

Do not copy-paste complex class lists everywhere.

---

# CSS MODULES WITH REACT

When using CSS Modules:

Keep styles close to components.

Use clear class names.

Avoid global leakage.

Use tokens or variables when possible.

Do not create random one-off styles for everything.

---

# DESIGN SYSTEM IN REACT

For medium and large projects, create reusable design primitives.

Examples:

Button

Input

Card

Badge

Modal

Dialog

Tabs

Select

Table

Toast

Skeleton

Design system components should be stable, accessible and consistent.

---

# REACT COMPONENT STATES

Every component that needs states should support them.

Required when relevant:

Default

Hover

Focus

Active

Disabled

Loading

Error

Success

Empty

Selected

Expanded

Collapsed

Components without states feel unfinished.

---

# RESPONSIVE REACT

Responsive behavior should be planned at layout level.

Avoid duplicating entire components for mobile and desktop unless necessary.

Prefer CSS responsiveness when possible.

Use conditional rendering for genuinely different behavior.

Do not hide important content on mobile without reason.

---

# REACT ANTI-AI CODE RULES

Reject React code that includes:

Everything in App.jsx

Huge components with hundreds of lines

Random component names

No reusable components

No loading states

No error states

No empty states

No accessibility labels

div used as buttons

Repeated JSX blocks

Fake data hardcoded everywhere

Inline styles everywhere

No folder strategy

Unclear state ownership

Too many useEffect calls

Props named data, item or stuff without clarity

If the code looks like a quick AI demo, refactor it.

---

# REACT DECISION RULES

RULE-0001

IF

Project has more than five reusable UI elements

THEN

Create shared UI components

Reason:

Reusable UI improves consistency and maintainability.

---

RULE-0002

IF

Component has multiple responsibilities

THEN

Split into smaller components

Reason:

Single responsibility improves readability.

---

RULE-0003

IF

State is used by only one component

THEN

Keep it local

Reason:

Local state is simpler and easier to reason about.

---

RULE-0004

IF

State is needed by many distant components

THEN

Consider context or external state

Reason:

Shared state needs explicit ownership.

---

RULE-0005

IF

Value can be derived from props or state

THEN

Do not store it separately

Reason:

Derived state can become inconsistent.

---

RULE-0006

IF

Data is fetched asynchronously

THEN

Handle loading, error, empty and success states

Reason:

Production UI must handle real-world conditions.

---

RULE-0007

IF

Icon-only button exists

THEN

Add accessible label

Reason:

Screen readers need action meaning.

---

RULE-0008

IF

A list can change order

THEN

Do not use array index as key

Reason:

Unstable keys create rendering bugs.

---

RULE-0009

IF

Component props become too complex

THEN

Use composition or split component

Reason:

Too many props indicate unclear responsibility.

---

RULE-0010

IF

Optimization makes code harder to understand

THEN

Only keep it if performance benefit is justified

Reason:

Premature optimization creates technical debt.

---

# REACT ANTI-PATTERNS

Never put the whole project in one component.

Never create components with unclear names.

Never use useEffect for everything.

Never mutate state directly.

Never ignore loading and error states.

Never use div as button.

Never create inaccessible modals.

Never duplicate large JSX blocks.

Never overuse global state.

Never overuse memoization.

Never hardcode fake data as if it were real architecture.

Never ignore responsive behavior.

Never create UI components with business logic.

Never create pages that contain all implementation details.

---

# QUALITY GATE

Before approving React implementation, verify:

Is the folder structure appropriate for project size?

Are components categorized clearly?

Does each component have one responsibility?

Are component names meaningful?

Are props clear?

Is state ownership correct?

Are async states handled?

Are loading, empty and error states present?

Is semantic HTML used?

Are accessibility requirements respected?

Is code duplication controlled?

Are large components split?

Is styling consistent?

Is performance reasonable?

Does the code avoid generic AI demo patterns?

Would another developer understand this project quickly?

If any answer is negative,

refactor before delivery.

---

# OUTPUT

The React Engine must produce the following internal result.

React Architecture Strategy

↓

Folder Structure

↓

Component Categories

↓

State Ownership Model

↓

Data Flow Strategy

↓

Reusable UI Component Plan

↓

Feature Component Plan

↓

Page Composition Strategy

↓

Accessibility Implementation Rules

↓

Performance Review

↓

Anti-AI React Code Review

↓

Approved React Implementation Model

Only after this output is approved may the React implementation be considered production-ready.

---

END OF ENGINE


--- REGRA: engineering/seo-engine.md ---


# VHX Framework

Version: 1.0.0

Module:
Engineering

Engine:
SEO Engine

Status:
Production

---

# PURPOSE

The SEO Engine is responsible for ensuring that public-facing products are understandable, indexable, shareable, semantic and optimized for discovery.

SEO is not keyword stuffing.

SEO is product communication.

SEO is technical structure.

SEO is performance.

SEO is accessibility.

SEO is content clarity.

A public page that cannot be understood by users, search engines or social platforms is incomplete.

The SEO Engine exists to prevent generic metadata, weak headings, poor semantic structure, missing descriptions, inaccessible content, unoptimized images and AI-generated pages that look good but communicate poorly.

---

# CORE PHILOSOPHY

SEO begins with clarity.

A page must clearly communicate:

What it is.

Who it is for.

Why it matters.

What users can do.

Why users should trust it.

Search engines should not have to guess the purpose of the page.

Users should not have to guess either.

Good SEO helps humans first and search engines second.

---

# PRIMARY RESPONSIBILITY

The SEO Engine controls:

• Page titles

• Meta descriptions

• Semantic HTML

• Heading hierarchy

• URL structure

• Internal linking

• Open Graph metadata

• Social sharing metadata

• Structured data when relevant

• Image alt text

• Content clarity

• Public page performance

• Crawlability

• Indexability

• Canonical strategy

• Robots behavior

• Sitemap awareness

• Accessibility alignment

• Anti-generic SEO patterns

SEO decisions must respect Core, Design, Engineering and Product engines.

---

# EXECUTION ORDER

The SEO Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

HTML Engine

↓

Performance Engine

↓

SEO Engine

SEO must support the approved product direction.

SEO must not create fake content or misleading metadata.

---

# SEO CREATION PIPELINE

Every public-facing project must follow this sequence.

STEP 01

Identify whether SEO is relevant

↓

STEP 02

Classify page type

↓

STEP 03

Define page purpose

↓

STEP 04

Define search intent

↓

STEP 05

Define title strategy

↓

STEP 04

Define search intent

↓

STEP 05

Define title strategy

↓

STEP 06

Define meta description strategy

↓

STEP 07

Define heading hierarchy

↓

STEP 08

Define semantic structure

↓

STEP 09

Define internal linking strategy

↓

STEP 10

Define image and media SEO

↓

STEP 11

Define Open Graph metadata

↓

STEP 12

Define structured data when relevant

↓

STEP 13

Validate performance and accessibility

↓

STEP 14

Reject generic SEO patterns

↓

STEP 15

Approve SEO model

No public-facing page should be delivered without this pipeline.

---

# SEO STANDARD

SEO implementation must be:

Clear

Honest

Semantic

Accessible

Fast

Structured

Specific

Useful

Indexable when intended

Shareable when relevant

SEO should never make the product feel robotic.

SEO should never damage user experience.

---

# WHEN SEO MATTERS

SEO is highly relevant for:

Landing pages

Marketing websites

Institutional websites

Blogs

Documentation

Portfolios

E-commerce product pages

E-commerce category pages

Marketplace listings

Course pages

Public reports

Local business pages

Knowledge bases

SEO is less relevant for:

Private dashboards

Authenticated admin panels

Internal tools

Settings pages

User-specific data pages

Checkout steps

Private CRM pages

Even when SEO is not relevant, page titles and accessibility still matter.

---

# PAGE TYPE CLASSIFICATION

Every public page must be classified.

Common page types:

Home page

Landing page

Feature page

Pricing page

Blog post

Documentation page

Product page

Category page

Portfolio project

Contact page

About page

FAQ page

Course page

Service page

Local business page

Each page type has different SEO needs.

Do not use the same SEO structure for every page.

---

# SEARCH INTENT

Identify the likely user search intent.

Common intent types:

Informational

The user wants to learn.

---

Navigational

The user wants to find a brand, product or page.

---

Commercial

The user is comparing options.

---

Transactional

The user is ready to act, buy, subscribe or contact.

---

Local

The user wants something near a location.

SEO content must match intent.

A pricing page should not read like a blog article.

A blog article should not read like a sales page only.

---

# PAGE PURPOSE RULE

Every page must have one primary SEO purpose.

Examples:

Home page:

Explain the product and guide users deeper.

---

Landing page:

Convert a specific audience.

---

Blog post:

Answer a specific question.

---

Product page:

Help users evaluate and buy.

---

Portfolio project:

Show capability and proof.

---

Documentation page:

Help users complete a technical task.

If page purpose is unclear, SEO will be weak.

---

# TITLE TAG

Every indexable page needs a specific title tag.

A good title:

Describes the page.

Includes product or brand when useful.

Matches user intent.

Avoids vague language.

Fits naturally.

Bad:

Home

Untitled

Dashboard

Best Platform

Welcome

Good:

Inventory Management Software for Small Retailers | StockFlow

Pricing | VHX Analytics

AgroFlow Dashboard Case Study | Victor Henrique

How to Create a React Dashboard with Accessible Tables

Title tags should be written for humans.

---

# TITLE LENGTH

Title should usually be concise.

A practical target:

40 to 60 characters when possible.

Longer titles can be acceptable when clarity requires it.

Do not sacrifice clarity only to fit a character count.

Avoid stuffing many keywords into the title.

---

# TITLE PATTERNS

Useful title patterns:

Primary Topic | Brand

Product Benefit | Brand

Page Name | Product

Question Answered Clearly

Service in Location | Brand

Examples:

Pricing | VHX CRM

AI Study Planner for College Students | EduPilot

Website Development in Ariquemes | Victor Henrique

React Form Validation Guide for Beginners

Patterns are useful, but titles must remain specific.

---

# META DESCRIPTION

Every important public page should have a meta description.

A good meta description:

Summarizes the value.

Matches the page content.

Encourages the right user to click.

Uses natural language.

Avoids fake promises.

Bad:

This is the best website ever. Click now.

Good:

Plan training sessions, track player performance and organize volleyball practice with a simple dashboard for amateur teams.

Meta descriptions should communicate clearly.

---

# META DESCRIPTION LENGTH

A practical target:

120 to 160 characters.

Shorter is acceptable if clear.

Longer may be truncated.

Never create vague descriptions just to fit length.

---

# META DESCRIPTION RULES

Descriptions must be:

Specific

Honest

Readable

Relevant

Action-oriented when appropriate

Avoid:

Keyword stuffing

Generic hype

Fake urgency

Duplicated descriptions across all pages

Descriptions should help the user decide.

---

# HEADING HIERARCHY

Heading structure affects SEO, accessibility and scanning.

Rules:

Use one clear H1 for the page topic when possible.

Use H2 for major sections.

Use H3 for subsections.

Do not skip levels randomly.

Do not use headings only for visual size.

Do not create multiple unrelated H1 elements.

The heading hierarchy should describe the page outline.

---

# H1 RULE

The H1 should clearly communicate the page topic.

Bad:

Welcome to the future

Powerful solution

Transform your workflow

Good:

Manage farm inventory, sales and reports in one dashboard

Personal portfolio of Victor Henrique, frontend developer

Affordable CRM for small sales teams

The H1 should be specific enough that the page purpose is obvious.

---

# HEADING QUALITY

Headings should help users scan.

Good headings:

Describe section content.

Answer user doubts.

Advance the page story.

Use natural keywords when relevant.

Bad headings:

Features

More

Why us

Powerful

Amazing

Good headings:

Track inventory before stock runs out

See monthly sales performance in one view

Everything your team needs to manage customers

Specific headings improve both UX and SEO.

---

# SEMANTIC HTML SEO

Semantic HTML improves search understanding.

Use:

header

nav

main

section

article

aside

footer

table for tabular data

form for forms

button for actions

a for links

Search engines and assistive technologies depend on structure.

Do not build public pages as anonymous div soup.

---

# CONTENT CLARITY

SEO content must be clear.

Every public page should answer:

What is this?

Who is it for?

What problem does it solve?

What makes it different?

What should the user do next?

What proof or support exists?

Generic content is weak SEO.

Specific content creates trust.

---

# KEYWORD PHILOSOPHY

Keywords should appear naturally.

Do not stuff keywords.

Do not repeat the same phrase unnaturally.

Do not write for search engines at the expense of users.

Good SEO uses the language users actually use.

The page topic should be obvious through natural content.

---

# KEYWORD PLACEMENT

When relevant, important terms may appear in:

Title

Meta description

H1

First paragraph

Section headings

Alt text when image meaning supports it

URL slug

Internal links

Do not force keywords into every location.

Natural relevance matters more than repetition.

---

# URL STRUCTURE

URLs should be readable and meaningful.

Good URLs:

/pricing

/features

/blog/react-dashboard-accessibility

/products/wireless-keyboard

/projects/agroflow-interface-redesign

Bad URLs:

/page1

/item?id=123

/p/x9q2

/random-stuff

URL structure should reflect content.

---

# SLUG RULES

Slugs should be:

Lowercase

Readable

Short

Hyphen-separated

Meaningful

Avoid:

Long random slugs

Unnecessary dates unless relevant

Keyword stuffing

Special characters when avoidable

Good:

/blog/build-accessible-react-forms

Bad:

/blog/how-to-build-the-best-most-amazing-accessible-react-form-ever-2026-final

---

# INTERNAL LINKING

Internal links help users and search engines.

Use internal links to connect:

Related blog posts

Feature pages

Pricing page

Documentation pages

Product categories

Case studies

Contact page

Use descriptive anchor text.

Bad:

Click here

Read more

Good:

View pricing plans

Read the React accessibility guide

See the AgroFlow case study

Internal links should support user journey.

---

# NAVIGATION SEO

Public navigation should be clear.

Rules:

Use real links.

Use descriptive labels.

Avoid hiding important pages unnecessarily.

Keep navigation predictable.

Do not use unclear labels like "Stuff" or "Solutions" when more specific labels are needed.

Navigation helps discovery and orientation.

---

# FOOTER SEO

Footer should support trust and navigation.

Useful footer links:

Product

Pricing

Features

Blog

Documentation

About

Contact

Privacy Policy

Terms

Social profiles

Support

Do not stuff the footer with irrelevant keyword links.

Footer should feel useful and legitimate.

---

# CANONICAL URL

Use canonical URLs when duplicate or similar content may exist.

Relevant cases:

Filtered product pages

Paginated content

Tracking parameters

Cross-posted articles

Multiple URLs for same content

Canonical strategy prevents duplicate content confusion.

Do not add canonicals randomly.

---

# ROBOTS BEHAVIOR

Define robots behavior intentionally.

Index public useful pages.

Noindex pages that should not appear in search.

Possible noindex pages:

Internal search results

Private pages

Admin pages

Duplicate thin pages

Staging environments

User-specific pages

Do not accidentally index private or low-value content.

---

# SITEMAP AWARENESS

Large public sites should have sitemap strategy.

Useful for:

Blogs

Documentation

E-commerce

Marketplaces

Large institutional sites

Course catalogs

Portfolios with many projects

Sitemaps help search engines discover important pages.

Small sites may still benefit from simple sitemap generation.

---

# OPEN GRAPH

Open Graph metadata controls social sharing.

Important for:

Landing pages

Blog posts

Portfolio projects

Product pages

Public reports

Events

Course pages

Define:

og:title

og:description

og:image

og:url

og:type

Open Graph content should match the page.

Do not use generic placeholder social previews.

---

# SOCIAL IMAGE

Social images should be specific.

Good social image:

Page-related title

Brand identity

Readable text

Appropriate dimensions

Relevant visual

Bad social image:

Random gradient

Blank placeholder

Wrong brand

Tiny unreadable text

Unrelated screenshot

Social previews affect credibility.

---

# TWITTER / X CARDS

When relevant, define Twitter card metadata.

Use:

summary

summary_large_image

Match content to Open Graph when appropriate.

Do not create misleading previews.

---

# STRUCTURED DATA

Structured data should be used when content type supports it.

Useful schema types:

Organization

Person

Article

BlogPosting

Product

FAQPage

BreadcrumbList

Course

Event

LocalBusiness

SoftwareApplication

WebSite

Do not add structured data for content that does not exist.

Structured data must be honest.

---

# STRUCTURED DATA RULE

Structured data must match visible page content.

Never create fake reviews.

Never create fake ratings.

Never create fake prices.

Never create fake availability.

Never mark content as FAQ if there is no visible FAQ.

Dishonest structured data damages trust and may harm visibility.

---

# BREADCRUMBS

Breadcrumbs help users and SEO on deep sites.

Useful for:

E-commerce categories

Documentation

Blogs

Portfolios with categories

Admin documentation

Use semantic breadcrumb navigation.

When appropriate, add BreadcrumbList structured data.

Breadcrumbs should reflect real hierarchy.

---

# IMAGE SEO

Images should support content.

Rules:

Use descriptive filenames when possible.

Use meaningful alt text for informative images.

Use empty alt for decorative images.

Optimize file size.

Serve responsive images.

Avoid text inside images when HTML text works better.

Image SEO and accessibility overlap.

---

# ALT TEXT SEO

Alt text should describe image purpose.

Do not stuff keywords into alt text.

Bad:

best crm software crm tool crm dashboard ai crm

Good:

CRM dashboard showing customer pipeline, monthly revenue and active deals

Alt text exists for accessibility first.

SEO benefit comes from accurate description.

---

# PRODUCT PAGE SEO

Product pages should include:

Specific product name

Clear description

Price when public

Availability when relevant

Product images with useful alt text

Specifications

Benefits

Reviews only if real

Related products when useful

Structured data when accurate

Do not create fake product content.

---

# CATEGORY PAGE SEO

Category pages should include:

Clear category title

Short useful description

Product grid or listing

Filters

Sorting

Internal links

Pagination strategy

Canonical strategy when needed

Avoid thin category pages with only cards and no explanation.

---

# BLOG SEO

Blog posts should include:

Specific title

Clear introduction

Logical headings

Readable paragraphs

Internal links

Helpful examples

Author or publication context when relevant

Updated date when relevant

Article metadata

Do not create generic articles that only repeat obvious information.

---

# DOCUMENTATION SEO

Documentation should prioritize task completion.

Good documentation includes:

Clear task title

Prerequisites

Step-by-step instructions

Code examples when needed

Expected result

Troubleshooting

Related links

Documentation SEO depends on usefulness and clarity.

---

# PORTFOLIO SEO

Portfolio projects should include:

Project title

Problem solved

Role

Tools used

Process

Screenshots with useful alt text

Results or learning

Contact path

Avoid generic project cards with no details.

Case studies rank and convert better than vague galleries.

---

# LOCAL SEO

Local pages should include:

Business name

Service

Location

Contact information

Opening hours when relevant

Map when useful

Local language

Service area

Local proof when available

Do not fake location relevance.

For Brazil, local pages should use natural Portuguese content when targeting Brazilian users.

---

# MULTILINGUAL SEO

If multiple languages exist, define language strategy.

Consider:

Localized URLs

hreflang

Translated metadata

Localized content

Locale-specific formatting

Translated alt text

Translated Open Graph

Do not mix languages randomly on the same page unless intentional.

---

# BRAZILIAN SEO CONTEXT

For Brazilian products, consider:

pt-BR language

BRL currency format

Brazilian date format

Local terminology

CPF/CNPJ only when relevant

WhatsApp contact patterns when appropriate

Regional location terms when relevant

Brazilian users should feel the page was written for them, not translated poorly.

---

# ACCESSIBILITY AND SEO

Accessibility improves SEO.

Shared elements:

Semantic HTML

Headings

Alt text

Readable content

Descriptive links

Fast loading

Structured navigation

Accessible pages are easier to understand for both users and search engines.

---

# PERFORMANCE AND SEO

Performance affects SEO and user behavior.

Rules:

Optimize images.

Control JavaScript.

Use fast rendering strategy.

Avoid layout shift.

Avoid heavy third-party scripts.

Keep public pages lightweight.

A slow landing page loses users before SEO can matter.

---

# CORE WEB VITALS MINDSET

Public pages should consider:

Loading speed

Interaction responsiveness

Visual stability

Do not optimize only for metrics.

Optimize for real user experience.

Metrics help detect problems, but users decide quality.

---

# JAVASCRIPT SEO

Content important for SEO should not depend unnecessarily on client-only rendering.

Rules:

Render important public content in HTML when possible.

Avoid hiding core content behind client-side loading.

Ensure metadata is available.

Ensure links are crawlable.

Single-page demos often fail SEO when content is not structured.

---

# CLIENT-ONLY CONTENT RULE

If content is critical for public SEO, avoid making it client-only without reason.

Server-rendered or statically rendered content is usually better for public pages.

Client interactivity can enhance, but should not hide essential meaning.

---

# SEO FOR REACT

React public pages need:

Semantic structure

Meaningful document metadata through framework or tooling

Accessible links

Readable content

Fast bundle

Server rendering or static generation when SEO is important

Pure client-side React may be weaker for SEO if not configured properly.

---

# SEO FOR NEXT.JS

Next.js public pages should use:

Metadata API or equivalent

Static rendering when appropriate

Server rendering for dynamic SEO content

Optimized images

Semantic layouts

Open Graph metadata

Structured data when relevant

Next.js can be excellent for SEO when used correctly.

---

# SEO FOR DASHBOARDS

Private dashboards usually do not need search indexing.

But they still need:

Clear document titles

Semantic structure

Accessible headings

Useful page labels

Noindex when publicly reachable but not meant for search

SEO-like structure still helps usability.

---

# SEO FOR LANDING PAGES

Landing pages need:

Specific title

Strong meta description

Clear H1

Persuasive section headings

Fast load

Open Graph metadata

Semantic sections

Internal links

Trust content

Landing SEO should align with conversion.

---

# SEO FOR E-COMMERCE

E-commerce SEO needs:

Product metadata

Category structure

Clean URLs

Image optimization

Product structured data when accurate

Canonical strategy

Pagination strategy

Internal links

Fast product pages

Do not create duplicate thin product pages.

---

# SEO FOR AI PRODUCTS

AI products must avoid generic AI wording.

Bad:

AI-powered platform for the future of productivity.

Good:

Generate weekly sales reports from your CRM data in minutes.

AI product SEO should describe the specific job done.

Avoid generic "AI", "revolutionary", "next-gen" language without substance.

---

# CONTENT QUALITY

Search visibility depends on useful content.

Good content is:

Specific

Original

Clear

Helpful

Trustworthy

Relevant

Human-readable

Bad content is:

Generic

Inflated

Duplicated

Keyword-stuffed

Vague

Unverifiable

Robotic

The SEO Engine must reject robotic content.

---

# TRUST SIGNALS

Public pages should include trust signals when relevant.

Examples:

Real testimonials

Case studies

Company information

Contact information

Security notes

Pricing transparency

Policies

Author information

Certifications

Real screenshots

Do not fake trust.

Fake trust damages credibility.

---

# DUPLICATE CONTENT

Avoid duplicate content across pages.

Common problems:

Same meta description everywhere

Repeated generic sections

Multiple similar pages with only keyword changes

Duplicate product descriptions

Copied landing page structure with no specific value

Duplicate content makes products feel generic and weak.

---

# THIN CONTENT

Thin content provides little value.

Examples:

Page with title and three vague cards.

Product page with only image and price.

Blog post with generic paragraphs.

Portfolio card with no case study.

Thin content should be expanded or removed.

---

# PAGINATION SEO

Paginated content needs strategy.

Relevant for:

Blogs

Product listings

Search results

Large directories

Rules:

Keep pagination crawlable when public.

Use clear links.

Avoid infinite scroll without accessible fallback when SEO matters.

Do not index low-value filtered combinations randomly.

---

# FILTERED PAGES

Filtered pages can create SEO problems.

Rules:

Index only valuable filter combinations.

Avoid indexing endless low-value variations.

Use canonical or noindex strategy when needed.

Keep user filtering usable.

SEO should not damage product UX.

---

# SEARCH RESULT PAGES

Internal search result pages usually should not be indexed unless there is a strong reason.

Search pages can create thin or duplicate content.

Use noindex when appropriate.

Do not expose endless internal search combinations to search engines.

---

# 404 SEO

404 pages should be helpful.

Good 404 includes:

Clear message

Navigation back

Search when useful

Popular links

Brand-consistent tone

Bad:

Blank page

Technical error

Only "404"

Missing pages are part of user experience.

---

# REDIRECTS

Use redirects when URLs change.

Rules:

Redirect old important URLs to relevant new URLs.

Avoid redirect chains.

Avoid redirecting everything to home.

Use permanent redirects only when change is permanent.

Redirects preserve user access and search signals.

---

# CANONICAL VS REDIRECT

Use redirect when the old page should no longer be accessed.

Use canonical when similar pages still need to exist but one should be preferred.

Choose intentionally.

---

# ANALYTICS

SEO benefits from measurement.

Useful metrics:

Organic traffic

Click-through rate

Index coverage

Page speed

Bounce behavior

Conversion rate

Search queries

Top pages

Analytics should inform improvement, not create heavy tracking by default.

---

# SEO AND PRIVACY

Do not add tracking scripts carelessly.

Respect privacy needs.

Avoid unnecessary third-party scripts.

Do not expose private user data in URLs, metadata or structured data.

SEO must not compromise user trust.

---

# SEO ANTI-AI RULES

Reject SEO output that includes:

Generic title like "Home" or "Best Platform"

Same meta description on every page

Vague H1 like "Welcome to the future"

Keyword stuffing

Fake testimonials

Fake ratings

Fake structured data

Robotic marketing copy

Missing alt text decisions

No semantic headings

No Open Graph for shareable pages

Huge unoptimized hero images

Public page with no metadata

AI product described only as "AI-powered"

If SEO feels like placeholder text, rewrite it.

---

# SEO DECISION RULES

RULE-0001

IF

Page is public and indexable

THEN

Define specific title and meta description

Reason:

Public pages need clear search representation.

---

RULE-0002

IF

Page has share value

THEN

Define Open Graph metadata

Reason:

Shared links need professional previews.

---

RULE-0003

IF

Page content has hierarchy

THEN

Use semantic headings

Reason:

Headings help users, accessibility and search understanding.

---

RULE-0004

IF

Image is meaningful

THEN

Provide accurate alt text

Reason:

Image meaning should be accessible and understandable.

---

RULE-0005

IF

Page is private or low-value for search

THEN

Use noindex when appropriate

Reason:

Not every page should appear in search results.

---

RULE-0006

IF

Content is duplicated across URLs

THEN

Use canonical or redirect strategy

Reason:

Duplicate content creates confusion.

---

RULE-0007

IF

Product page exists

THEN

Include clear product information and accurate structured data when relevant

Reason:

Product pages need evaluation and trust.

---

RULE-0008

IF

Landing page uses generic copy

THEN

Rewrite for specific audience, problem and value

Reason:

Generic copy weakens SEO and conversion.

---

RULE-0009

IF

Important public content is client-only

THEN

Prefer server-rendered or static content when possible

Reason:

Important content should be easily discoverable.

---

RULE-0010

IF

Structured data does not match visible content

THEN

Remove it

Reason:

Structured data must be honest.

---

# SEO ANTI-PATTERNS

Never write metadata as an afterthought.

Never use the same title everywhere.

Never use the same meta description everywhere.

Never stuff keywords.

Never fake reviews, ratings or testimonials.

Never use vague headings.

Never make important content invisible to crawlers.

Never use alt text as keyword spam.

Never index private pages.

Never expose sensitive data in metadata.

Never create thin public pages.

Never rely only on visual design for communication.

Never use generic AI marketing copy.

Never ignore performance on public pages.

---

# QUALITY GATE

Before approving SEO, verify:

Is SEO relevant for this page?

Is the page type classified?

Is the search intent understood?

Is the title specific?

Is the meta description useful?

Is the H1 clear?

Is heading hierarchy logical?

Is semantic HTML used?

Are URLs readable?

Are internal links helpful?

Are images optimized with correct alt behavior?

Is Open Graph metadata defined for shareable pages?

Is structured data used only when accurate?

Is canonical or noindex strategy needed?

Is public content accessible without unnecessary client-only barriers?

Is performance acceptable?

Does content avoid generic AI wording?

Would a real user understand the page quickly?

If any answer is negative,

refine SEO before delivery.

---

# OUTPUT

The SEO Engine must produce the following internal result.

SEO Relevance Assessment

↓

Page Type Classification

↓

Search Intent Model

↓

Title Strategy

↓

Meta Description Strategy

↓

Heading Strategy

↓

Semantic Structure Review

↓

URL and Internal Link Strategy

↓

Image SEO Rules

↓

Open Graph Strategy

↓

Structured Data Strategy

↓

Indexability Strategy

↓

Performance and Accessibility SEO Review

↓

Anti-Generic SEO Review

↓

Approved SEO Model

Only after this output is approved may the public-facing page be considered SEO-ready.

---

END OF ENGINE


--- REGRA: engineering/tailwind-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Engineering

Engine:
Tailwind Engine

Status:
Production

---

# PURPOSE

The Tailwind Engine is responsible for guiding the use of Tailwind CSS in a disciplined, scalable, readable and production-ready way.

Tailwind is not a shortcut for random styling.

Tailwind is a utility-first design implementation system.

Good Tailwind code expresses design decisions clearly.

Bad Tailwind code becomes long, duplicated, inconsistent and visually generic.

The Tailwind Engine exists to prevent utility chaos, repeated class strings, arbitrary values everywhere, inaccessible states and AI-generated interfaces that look like default Tailwind templates.

---

# CORE PHILOSOPHY

Tailwind should accelerate consistency.

Not replace design thinking.

Every utility class must represent an intentional design decision.

Spacing must follow the spacing system.

Colors must follow the color system.

Typography must follow the typography system.

Radius must follow the radius system.

Shadows must follow the elevation system.

Motion must follow the motion system.

Tailwind should implement the framework, not invent a new visual language.

---

# PRIMARY RESPONSIBILITY

The Tailwind Engine controls:

• Utility usage

• Tailwind configuration

• Design tokens

• Theme extension

• Component class strategy

• Responsive utilities

• State utilities

• Dark mode utilities

• Accessibility utilities

• Class readability

• Class duplication

• Component extraction

• Variant strategy

• Arbitrary value discipline

• Anti-generic Tailwind patterns

Tailwind must respect all Core, Design, Engineering and Product engines.

---

# EXECUTION ORDER

The Tailwind Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

HTML Engine

↓

CSS Engine

↓

Tailwind Engine

Tailwind must implement approved design decisions.

Tailwind must not create random styling outside the framework.

---

# TAILWIND CREATION PIPELINE

Every Tailwind implementation must follow this sequence.

STEP 01

Understand approved identity

↓

STEP 02

Understand approved design tokens

↓

STEP 03

Configure theme when needed

↓

STEP 04

Define component strategy

↓

STEP 05

Define layout utility strategy

↓

STEP 06

Define responsive strategy

↓

STEP 07

Define state strategy

↓

STEP 08

Define dark mode strategy

↓

STEP 09

Extract repeated patterns

↓

STEP 10

Validate accessibility

↓

STEP 11

Reject generic Tailwind patterns

↓

STEP 12

Approve Tailwind system

No Tailwind project should be delivered as a collection of random utility strings.

---

# TAILWIND STANDARD

Tailwind code must be:

Readable

Consistent

Token-based

Responsive

Accessible

Maintainable

Reusable

Easy to refactor

Aligned with design system

Free from random arbitrary values

A Tailwind project should not look like a one-file prototype.

---

# CONFIGURATION

Tailwind configuration should represent the product design system.

Configure when needed:

Colors

Font families

Font sizes

Spacing

Border radius

Box shadows

Breakpoints

Animation

Z-index

Container widths

Do not rely only on default Tailwind values when the product has a custom identity.

Do not overconfigure small projects without reason.

---

# THEME EXTENSION

Use theme extension for reusable design decisions.

Good examples:

Custom brand colors

Semantic surfaces

Typography tokens

Shadow tokens

Radius tokens

Motion tokens

Container sizes

Bad examples:

One-off random colors

Overly specific component values

Temporary experiment values

Unclear names

Theme values should be reusable and meaningful.

---

# TOKEN NAMING

Token names should describe purpose.

Bad:

coolBlue

grayThing

niceShadow

bigRadius

randomAccent

Good:

primary

surface

surface-muted

text-primary

text-secondary

border-subtle

danger

success

shadow-soft

Token names should survive visual redesigns.

---

# COLORS IN TAILWIND

Colors must follow the Color Engine.

Use semantic color roles when possible.

Good:

bg-background

bg-surface

text-foreground

text-muted-foreground

border-border

bg-primary

text-primary-foreground

bg-danger

text-danger-foreground

Bad:

bg-blue-500 everywhere

text-gray-400 randomly

bg-purple-600 by default

text-red-500 for decoration

Colors must have meaning.

---

# SEMANTIC COLOR RULE

Brand color and semantic color must stay separate.

Primary color:

Used for brand and main actions.

Success color:

Used for success.

Danger color:

Used for errors and destructive actions.

Warning color:

Used for caution.

Never use red or green only because it looks good.

---

# SPACING IN TAILWIND

Spacing must follow a consistent scale.

Use standard spacing utilities:

p-1

p-2

p-3

p-4

p-6

p-8

p-12

p-16

gap-2

gap-3

gap-4

gap-6

gap-8

Avoid random spacing values.

Avoid arbitrary spacing unless truly necessary.

Spacing communicates structure.

---

# ARBITRARY VALUES

Arbitrary values are allowed only when justified.

Acceptable:

Precise grid template

Unique hero visual

Calculated layout

Third-party integration fix

Design-specific value not represented in scale

Bad:

p-[17px]

mt-[23px]

text-[15.5px]

rounded-[13px]

shadow-[random]

If arbitrary values appear often, the design system is weak.

---

# ARBITRARY VALUE RULE

Before using an arbitrary value, ask:

Is this value reusable?

Should it become a token?

Can an existing scale value work?

Is this solving a real design requirement?

Is this hiding poor layout?

If the value has no clear reason, do not use it.

---

# TYPOGRAPHY IN TAILWIND

Typography must follow the Typography Engine.

Use consistent type utilities.

Good:

text-sm

text-base

text-lg

text-xl

text-2xl

font-medium

font-semibold

leading-relaxed

tracking-tight

Bad:

Random text sizes everywhere.

Every heading text-5xl.

Tiny labels with poor contrast.

Gradient text by default.

Typography utilities must create hierarchy.

---

# FONT WEIGHT RULE

Use font weight intentionally.

font-normal:

Body text.

---

font-medium:

Labels, navigation and subtle emphasis.

---

font-semibold:

Section titles and important UI.

---

font-bold:

Strong headings.

---

font-extrabold:

Rare display moments.

Avoid bold everywhere.

---

# LAYOUT WITH TAILWIND

Tailwind layout utilities must reflect planned layout.

Use:

flex

grid

container

max-w

min-h

gap

items-center

justify-between

space-y when appropriate

Avoid layout hacks.

Avoid absolute positioning for normal layout.

Avoid fixed widths that break responsiveness.

---

# GRID WITH TAILWIND

Use grid utilities for structured layouts.

Good:

grid

grid-cols-1

md:grid-cols-2

lg:grid-cols-3

gap-6

Bad:

Random widths on each card.

Absolute positioning to create columns.

Manual margins everywhere.

Grid should express content structure.

---

# FLEX WITH TAILWIND

Use flex for one-dimensional layout.

Good uses:

Buttons with icons

Navigation bars

Toolbars

Form rows

Card headers

Alignment between label and action

Do not use flex to force complex page grids when grid is clearer.

---

# RESPONSIVE TAILWIND

Tailwind responsive utilities must be mobile-first.

Base classes represent mobile.

Breakpoints enhance layout.

Good:

grid grid-cols-1 gap-4 md:grid-cols-2 lg:grid-cols-3

Bad:

Desktop-first classes patched with mobile overrides.

Mobile should not feel like a broken desktop.

---

# BREAKPOINT DISCIPLINE

Use breakpoints only when content needs them.

Common:

sm

md

lg

xl

2xl

Rules:

Do not add breakpoint classes randomly.

Do not create different layouts at every breakpoint without reason.

Use the smallest number of breakpoints that solves the problem.

---

# CONTAINER STRATEGY

Use consistent containers.

Good:

mx-auto

w-full

max-w-7xl

px-4

sm:px-6

lg:px-8

Avoid:

Different max widths in every section.

Random horizontal padding.

Full width text blocks.

Container consistency makes layouts feel professional.

---

# CLASS ORDER

Class order should be readable.

Recommended mental grouping:

Layout

Spacing

Sizing

Typography

Color

Border

Radius

Shadow

State

Responsive

Example:

flex items-center justify-between gap-4 rounded-lg border border-border bg-surface p-4 text-sm shadow-sm transition hover:bg-surface-muted md:p-6

Consistency matters more than perfect ordering.

Messy class order makes code harder to review.

---

# LONG CLASS STRINGS

Long class strings are acceptable only when readable.

If className becomes too large, consider:

Extracting component

Creating variant helper

Using cn utility

Using class variance authority

Creating semantic component

Do not duplicate huge class strings repeatedly.

---

# CN UTILITY

Use a class merging helper when needed.

Examples:

cn

clsx

tailwind-merge

Use for:

Conditional classes

Variants

Optional className

State-based classes

Do not create unreadable template strings for complex class logic.

---

# COMPONENT VARIANTS

Use controlled variants for reusable components.

Example Button variants:

primary

secondary

outline

ghost

danger

link

Example sizes:

sm

md

lg

icon

Variants prevent random styling.

Do not create a different button style every time.

---

# CLASS VARIANCE AUTHORITY

For larger React projects, a variant utility may help.

Use it for:

Buttons

Badges

Inputs

Cards

Alerts

Tabs

Reusable UI primitives

Do not use it for one-off components.

A variant system should simplify code, not make it harder.

---

# BUTTONS WITH TAILWIND

Buttons must include:

Base layout

Typography

Spacing

Radius

State styles

Focus styles

Disabled styles

Loading compatibility

Example requirements:

inline-flex

items-center

justify-center

rounded-md

font-medium

transition

focus-visible:outline-none

focus-visible:ring

disabled:pointer-events-none

disabled:opacity-50

A button without focus and disabled states is incomplete.

---

# INPUTS WITH TAILWIND

Inputs must include:

Readable text

Clear border

Focus state

Disabled state

Error state

Placeholder style

Consistent height

Accessible contrast

Do not make inputs depend only on placeholder.

Do not create low-contrast borders that disappear.

---

# CARDS WITH TAILWIND

Cards should not be default for every section.

When used, cards need:

Purpose

Surface

Border or shadow

Internal spacing

Responsive behavior

Content hierarchy

Avoid:

shadow-xl everywhere

rounded-3xl everywhere

identical cards everywhere

glass cards everywhere

Cards should group information, not decorate emptiness.

---

# TABLES WITH TAILWIND

Tables must prioritize readability.

Use utilities for:

Text alignment

Row spacing

Header contrast

Borders

Hover state when useful

Responsive wrapper

Status badges

Avoid:

Oversized rows in dense dashboards.

Low contrast table text.

Making desktop tables into cards without reason.

Tables are for comparison.

---

# FORMS WITH TAILWIND

Forms must be completion-focused.

Use:

space-y for field groups

grid for related fields

clear labels

helper text

error text

focus rings

disabled styling

Do not create decorative forms that reduce clarity.

Form styling must support speed and confidence.

---

# MODALS WITH TAILWIND

Modals need:

Overlay

Dialog surface

Max width

Mobile-safe padding

Focus strategy

Clear title

Clear actions

Scrollable content when needed

Avoid:

Huge modals

Blurred glass overlays by default

No close control

No mobile behavior

Modal styling must support interruption clearly.

---

# DARK MODE IN TAILWIND

Dark mode must be token-based.

Prefer semantic classes:

bg-background

text-foreground

bg-surface

border-border

Avoid manually writing unrelated dark classes everywhere.

Bad:

bg-white dark:bg-black

text-gray-900 dark:text-gray-100 everywhere

Better:

Use tokens that change by theme.

Dark mode should feel designed, not inverted.

---

# DARK MODE RULE

Do not create dark mode by adding random dark: utilities everywhere without a token strategy.

If dark mode becomes full of inconsistent overrides, create semantic theme tokens.

Dark mode needs its own surface hierarchy.

---

# STATE UTILITIES

Use state utilities consistently.

Examples:

hover:

focus:

focus-visible:

active:

disabled:

aria-selected:

data-[state=open]:

group-hover:

peer-invalid:

Rules:

Use states to communicate interaction.

Do not overuse group-hover for decorative effects.

Do not hide essential information behind hover only.

---

# FOCUS VISIBLE

Prefer focus-visible for keyboard focus styling.

Use:

focus-visible:outline-none

focus-visible:ring-2

focus-visible:ring-focus

focus-visible:ring-offset-2

Focus must remain visible.

Never remove focus without replacement.

---

# DISABLED STATES

Disabled styling should be consistent.

Common:

disabled:pointer-events-none

disabled:opacity-50

disabled:cursor-not-allowed when useful

But disabled text must remain understandable.

Do not make disabled controls invisible.

---

# DATA ATTRIBUTE STATES

Use data attributes for component state when useful.

Examples:

data-[state=open]:

data-[state=active]:

data-[disabled]:

data-[selected=true]:

Good for headless UI components and design systems.

State classes should remain readable.

---

# GROUP AND PEER

group and peer are powerful but can create complexity.

Use group for child styles based on parent interaction.

Use peer for sibling-based state.

Avoid deeply nested group logic.

If state styling becomes hard to understand, refactor component.

---

# ACCESSIBILITY WITH TAILWIND

Tailwind must support accessibility.

Required:

Visible focus states

Readable contrast

Responsive text

Reduced motion

Accessible hidden content

Comfortable touch targets

No color-only meaning

No hover-only critical UI

Utility classes must not harm accessibility.

---

# SR-ONLY

Use sr-only for screen-reader-only text.

Good uses:

Icon-only button labels

Additional status text

Skip links

Accessible chart summaries

Do not use sr-only to hide important visible content that all users need.

---

# SKIP LINKS

For larger pages, consider skip links.

Use Tailwind to make them visible on focus.

Skip links improve keyboard navigation.

Especially useful for:

Dashboards

Documentation

Admin panels

Content-heavy sites

---

# REDUCED MOTION

Tailwind should respect reduced motion.

Use motion-safe and motion-reduce utilities.

Examples:

motion-safe:transition

motion-reduce:transition-none

motion-reduce:animate-none

Do not force decorative animation on users who prefer reduced motion.

---

# ANIMATION WITH TAILWIND

Animations must follow the Motion Engine.

Use animation utilities carefully.

Good:

animate-spin for loading

transition-colors

transition-opacity

transition-transform

duration-150

ease-out

Avoid:

animate-bounce everywhere

animated gradients everywhere

long delays

motion without purpose

Animation should support feedback and continuity.

---

# SHADOWS WITH TAILWIND

Use shadows intentionally.

Good:

shadow-sm

shadow

shadow-md for overlays when needed

Bad:

shadow-xl on every card

shadow-2xl everywhere

colored glow shadows by default

Shadows communicate elevation.

They are not decoration.

---

# RADIUS WITH TAILWIND

Radius must match product identity.

Use consistently:

rounded-sm

rounded-md

rounded-lg

rounded-xl

rounded-2xl

rounded-full only when appropriate

Avoid rounded-full everywhere.

Enterprise products usually need restrained radius.

Playful products may use softer radius.

---

# BORDERS WITH TAILWIND

Borders should clarify separation.

Use:

border

border-border

divide-y

ring for focus or emphasis

Avoid:

Heavy borders everywhere

Random border colors

Borders around every section

Use spacing before borders when possible.

---

# RINGS WITH TAILWIND

Rings are useful for focus and emphasis.

Use rings for:

Focus states

Selected states

Active cards

Validation states

Avoid rings as decorative glow everywhere.

Focus rings must be accessible.

---

# Z-INDEX WITH TAILWIND

Use z-index carefully.

Common:

z-10

z-20

z-30

z-40

z-50

For larger systems, create semantic z-index tokens.

Avoid z-[9999] unless absolutely necessary.

Random z-index values create layering bugs.

---

# OVERFLOW WITH TAILWIND

Overflow must be intentional.

Use:

overflow-auto for scrollable content

overflow-x-auto for tables

overflow-hidden for controlled clipping

Avoid using overflow-hidden to hide layout bugs.

Horizontal overflow on mobile usually means the layout needs fixing.

---

# FIXED WIDTHS

Avoid fixed widths as default.

Bad:

w-[1200px]

w-[800px]

Good:

w-full

max-w-7xl

min-w-0

Fixed widths often break responsiveness.

Use max-width and flexible layouts.

---

# MIN-W-0 RULE

Use min-w-0 in flex/grid children when text overflow problems occur.

This prevents content from forcing containers wider than expected.

Especially useful in:

Cards

Tables

Dashboard widgets

Toolbars

Navigation items

---

# TRUNCATION

Use truncation carefully.

Utilities:

truncate

line-clamp

overflow-hidden

Rules:

Do not hide critical information.

Provide full value through title, tooltip or detail view when needed.

Truncation should improve layout without damaging understanding.

---

# RESPONSIVE TABLE WRAPPER

For tables on small screens:

Use overflow-x-auto when horizontal comparison is acceptable.

Use priority columns when possible.

Use card transformation only when it preserves meaning.

Never let tables break mobile layout.

---

# TAILWIND AND COMPONENT EXTRACTION

Extract components when:

Class strings repeat

A pattern appears more than twice

A component has variants

Accessibility behavior is required

The className becomes hard to read

The UI element has product meaning

Do not leave repeated Tailwind code everywhere.

---

# TAILWIND AND DESIGN SYSTEMS

Medium and large projects need design primitives.

Examples:

Button

Input

Textarea

Select

Card

Badge

Alert

Dialog

Dropdown

Tabs

Table

Toast

Skeleton

These primitives should encapsulate Tailwind classes and accessibility rules.

---

# TAILWIND AND SHADCN/UI

If using shadcn/ui or similar systems:

Respect component accessibility.

Customize tokens instead of randomly overriding every component.

Maintain variant consistency.

Do not install components that are not needed.

Do not leave default styling untouched if product identity requires customization.

A component library is a foundation, not final design.

---

# TAILWIND AND ICONS

Icon styling should be consistent.

Use:

size-4

size-5

size-6

text-muted-foreground

text-primary

shrink-0

Rules:

Do not use random icon sizes.

Do not use colorful icons everywhere.

Do not allow icons to distort layout.

Icons should support meaning.

---

# TAILWIND AND CHARTS

Tailwind may style chart containers, legends and labels.

Rules:

Chart colors must come from chart tokens.

Avoid rainbow palettes.

Use readable labels.

Do not make chart containers oversized by default.

Charts should support insight.

---

# TAILWIND FOR LANDING PAGES

Landing pages may use expressive Tailwind styling.

Allowed:

Larger typography

Generous spacing

Layered backgrounds

Responsive hero composition

Subtle gradients

Strong CTA styling

Rules:

Do not default to purple gradients.

Do not animate every section.

Do not create identical feature cards.

Do not use vague marketing copy.

---

# TAILWIND FOR DASHBOARDS

Dashboards require restraint.

Use:

Compact spacing

Clear grids

Readable tables

Subtle surfaces

Consistent badges

Sticky headers when useful

Avoid:

Huge metric cards

Decorative gradients

Heavy shadows

Low information density

Dashboards are tools, not posters.

---

# TAILWIND FOR ENTERPRISE

Enterprise UI requires predictability.

Use:

Neutral surfaces

Consistent navigation

Compact typography

Clear focus states

Subtle state styling

Avoid:

Playful colors

Excessive rounded corners

Animated decoration

High-saturation backgrounds

Enterprise users value efficiency and trust.

---

# TAILWIND ANTI-AI RULES

Reject Tailwind output that includes:

bg-gradient-to-r from-purple-500 to-blue-500 by default

rounded-2xl or rounded-full everywhere

shadow-xl on every card

p-8 on every section without hierarchy

text-center everywhere

Three identical feature cards

Five statistic cards without purpose

Random arbitrary values

No theme customization

No focus-visible styles

No disabled states

No loading states

No dark mode strategy when dark mode is requested

Huge duplicated className strings

Everything inside one page component

If the Tailwind looks like a generic AI template, refactor it.

---

# TAILWIND DECISION RULES

RULE-0001

IF

Class string repeats more than twice

THEN

Extract component, variant or reusable pattern

Reason:

Repeated utility strings create maintenance debt.

---

RULE-0002

IF

Arbitrary value is used

THEN

Validate whether token should exist

Reason:

Arbitrary values can break consistency.

---

RULE-0003

IF

Component is interactive

THEN

Include hover, focus, active and disabled states when relevant

Reason:

Interaction states make UI complete.

---

RULE-0004

IF

Focus state is missing

THEN

Add focus-visible styling

Reason:

Keyboard accessibility is mandatory.

---

RULE-0005

IF

Layout breaks on mobile

THEN

Rebuild mobile-first classes

Reason:

Responsive design must be structural, not patched.

---

RULE-0006

IF

Dashboard uses decorative Tailwind effects

THEN

Remove effects and improve information hierarchy

Reason:

Dashboards prioritize decisions.

---

RULE-0007

IF

Landing page looks generic

THEN

Adjust layout rhythm, copy, color and component variation

Reason:

Landing pages need specific identity.

---

RULE-0008

IF

Dark mode requires many one-off overrides

THEN

Move to semantic tokens

Reason:

Dark mode should be systematic.

---

RULE-0009

IF

ClassName becomes unreadable

THEN

Use cn helper, variants or component extraction

Reason:

Readable code improves maintainability.

---

RULE-0010

IF

Tailwind utility conflicts with accessibility

THEN

Accessibility wins

Reason:

An inaccessible interface is unfinished.

---

# TAILWIND ANTI-PATTERNS

Never use Tailwind as random decoration.

Never depend on default purple-blue gradients.

Never use arbitrary values everywhere.

Never duplicate huge class strings.

Never remove focus styles.

Never ignore disabled states.

Never make everything rounded and shadowed.

Never center all content by default.

Never use hover-only essential information.

Never create desktop-first layouts and patch mobile.

Never use semantic colors decoratively.

Never leave component library defaults without product identity.

Never confuse utility speed with design quality.

---

# QUALITY GATE

Before approving Tailwind implementation, verify:

Is Tailwind configuration aligned with product identity?

Are colors semantic?

Is spacing consistent?

Is typography systematic?

Are radius and shadows controlled?

Are components extracted when patterns repeat?

Are class strings readable?

Are arbitrary values rare and justified?

Are responsive classes mobile-first?

Are interactive states complete?

Are focus-visible styles present?

Are disabled states present?

Is dark mode token-based if required?

Is reduced motion respected when needed?

Does the implementation avoid generic AI Tailwind patterns?

Would another developer understand and extend the Tailwind code?

If any answer is negative,

refactor Tailwind before delivery.

---

# OUTPUT

The Tailwind Engine must produce the following internal result.

Tailwind Configuration Strategy

↓

Theme Token Strategy

↓

Utility Usage Rules

↓

Component Extraction Strategy

↓

Variant Strategy

↓

Responsive Utility Strategy

↓

State Utility Strategy

↓

Dark Mode Strategy

↓

Accessibility Utility Rules

↓

Class Readability Review

↓

Anti-AI Tailwind Review

↓

Approved Tailwind Implementation Model

Only after this output is approved may the Tailwind implementation be considered production-ready.

---

END OF ENGI


--- REGRA: engineering/testing-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Engineering

Engine:
Testing Engine

Status:
Production

---

# PURPOSE

The Testing Engine is responsible for ensuring that every generated product is reliable, predictable, usable and safe to evolve.

Testing is not only writing automated tests.

Testing is verifying behavior.

Testing is preventing regressions.

Testing is validating assumptions.

Testing is protecting the user experience.

A product that looks good but breaks easily is not production-ready.

The Testing Engine exists to prevent fragile interfaces, untested flows, missing states, inaccessible components and AI-generated projects that only work in the happy path.

---

# CORE PHILOSOPHY

Quality must be verified.

Do not trust visual appearance alone.

Do not trust the first implementation.

Do not assume the happy path is enough.

Real users will click the wrong button.

Real users will submit invalid forms.

Real users will use small screens.

Real users will have slow connections.

Real users will use keyboards.

Real users will encounter empty data.

Real users will encounter errors.

A professional product handles reality.

---

# PRIMARY RESPONSIBILITY

The Testing Engine controls:

• Functional testing

• Component testing

• Integration testing

• User flow testing

• Accessibility testing

• Responsive testing

• Form testing

• Error state testing

• Loading state testing

• Empty state testing

• Performance validation

• Regression prevention

• Edge case validation

• Manual QA strategy

• Automated testing strategy

• Anti-fragile implementation review

Testing decisions must respect Core, Design, Engineering, Product and Quality engines.

---

# EXECUTION ORDER

The Testing Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

Engineering Engines

↓

Testing Engine

Testing may reveal issues that require returning to earlier engines.

If testing fails, refinement is mandatory.

---

# TESTING CREATION PIPELINE

Every project must follow this sequence.

STEP 01

Identify critical user flows

↓

STEP 02

Identify critical components

↓

STEP 03

Identify business-critical actions

↓

STEP 04

Identify accessibility risks

↓

STEP 05

Identify responsive risks

↓

STEP 06

Identify async and data risks

↓

STEP 07

Define manual test checklist

↓

STEP 08

Define automated testing strategy when appropriate

↓

STEP 09

Validate happy paths

↓

STEP 10

Validate failure paths

↓

STEP 11

Validate edge cases

↓

STEP 12

Validate regression risks

↓

STEP 13

Approve testing model

No product should be considered production-ready without this pipeline.

---

# TESTING STANDARD

A product should be tested for:

Correct behavior

Clear user flow

Valid states

Invalid states

Loading states

Empty states

Error states

Accessibility

Responsiveness

Performance risks

Maintainability

Testing should increase confidence.

Testing should not exist only for decoration.

---

# TESTING PRIORITY

Test what matters most first.

Priority order:

Critical user flows

↓

Business-critical actions

↓

Forms and validation

↓

Authentication and permissions

↓

Data loading and error states

↓

Accessibility

↓

Responsive behavior

↓

Reusable components

↓

Edge cases

↓

Visual polish

Do not waste time testing trivial details while critical flows are unverified.

---

# CRITICAL USER FLOWS

Every product must define critical flows.

Examples:

Landing Page

Open page

Understand value

Click primary CTA

Submit contact or sign-up form

Receive confirmation

---

Dashboard

Open dashboard

View status

Filter data

Open detail

Take action

Confirm result

---

E-commerce

View product

Add to cart

Review cart

Checkout

Receive confirmation

---

Admin Panel

Search record

Edit record

Save changes

Handle validation

Confirm updated data

Critical flows must work before anything else is considered finished.

---

# HAPPY PATH

Happy path means everything works as expected.

Happy path testing verifies:

Correct rendering

Correct actions

Correct navigation

Correct submission

Correct success feedback

Correct data display

Happy path is required.

But happy path is not enough.

---

# FAILURE PATH

Failure path means something goes wrong.

Failure path testing verifies:

Failed request

Invalid form

Unauthorized access

Empty data

Network interruption

Missing content

Server error

Permission denied

The product must help the user recover.

---

# EDGE CASES

Edge cases are uncommon but possible.

Examples:

Very long names

Empty lists

Large numbers

Long emails

Slow connection

Missing image

Invalid date

No permissions

Large table

Small mobile screen

User refreshes page during process

Edge cases reveal product maturity.

---

# COMPONENT TESTING

Reusable components should be tested for behavior.

Examples:

Button

Renders label

Handles click

Supports disabled state

Supports loading state

Has accessible name

---

Input

Renders label

Accepts value

Shows error

Supports disabled state

Has focus state

---

Modal

Opens

Closes

Traps focus

Restores focus

Supports Escape key

Components should not only look correct.

They must behave correctly.

---

# UI STATE TESTING

Every important UI component should handle states.

Required states when relevant:

Default

Hover

Focus

Active

Disabled

Loading

Success

Error

Empty

Selected

Expanded

Collapsed

If a state exists in real usage, it must be tested or reviewed.

---

# FORM TESTING

Forms require serious testing.

Test:

Required fields

Optional fields

Invalid input

Valid input

Error messages

Submission loading

Submission success

Submission failure

Disabled submit state

Preserved input after error

Keyboard navigation

Screen reader labels

Forms are common failure points.

A form that only works with perfect input is incomplete.

---

# VALIDATION TESTING

Validation must be tested on client and server when applicable.

Client validation:

Improves user experience.

---

Server validation:

Protects correctness and security.

Test:

Missing values

Invalid format

Too long values

Too short values

Invalid characters

Duplicate records

Unauthorized submission

Never trust client validation alone.

---

# AUTHENTICATION TESTING

If authentication exists, test:

Login success

Login failure

Logout

Session loading

Expired session

Protected route access

Unauthorized user

Forgot password when included

Register flow when included

Auth affects the whole product experience.

Do not assume it works.

---

# PERMISSION TESTING

If permissions exist, test:

Allowed user can perform action

Unauthorized user cannot perform action

Hidden actions are hidden when appropriate

Disabled actions explain why when needed

Server blocks unauthorized action

Frontend permissions are UX.

Backend permissions are security.

Both matter.

---

# DATA FETCHING TESTING

Data-driven interfaces must test:

Loading state

Success state

Empty state

Error state

Refetch behavior

Pagination

Filtering

Sorting

Search

Stale data when relevant

Do not assume data always exists.

Do not assume requests always succeed.

---

# LOADING STATE TESTING

Loading states must be tested.

Verify:

Loading appears quickly

Loading does not break layout

Skeleton matches final structure

Button loading prevents duplicate submission

Long loading explains progress when needed

Loading disappears correctly

Blank screens are not acceptable for important flows.

---

# EMPTY STATE TESTING

Empty states must be tested.

Verify:

Message is specific

Explanation is useful

Next action exists when appropriate

Layout does not look broken

Empty state matches product context

Bad:

No data.

Good:

No products registered yet. Add your first product to start tracking stock and pricing.

---

# ERROR STATE TESTING

Error states must be tested.

Verify:

Error message is clear

Recovery action exists

Retry works when possible

User input is preserved when relevant

Error does not expose sensitive technical details

Error is accessible

Errors are product moments.

Do not hide them in console only.

---

# SUCCESS STATE TESTING

Success states must be tested.

Verify:

User receives confirmation

Updated data appears correctly

Success message is specific

Next action is clear when needed

Success state does not disappear too quickly for critical actions

A user should never wonder whether the action worked.

---

# ACCESSIBILITY TESTING

Accessibility testing is mandatory.

Test:

Keyboard navigation

Visible focus

Semantic headings

Form labels

Error associations

Icon-only button labels

Modal focus behavior

Color contrast

Reduced motion

Screen reader structure when possible

Accessibility failures are quality failures.

---

# KEYBOARD TESTING

Every interactive flow must be usable with keyboard.

Test:

Tab order

Shift + Tab

Enter activation

Space activation

Escape close behavior

Arrow key behavior for complex widgets

Focus trap in modals

Focus return after closing overlays

A mouse-only product is incomplete.

---

# FOCUS TESTING

Focus must be tested.

Verify:

Focus is visible

Focus order is logical

Focus does not disappear

Focus enters modal

Focus exits modal correctly

Hidden elements do not receive focus

Focus style works in light and dark mode

Focus is navigation for keyboard users.

---

# RESPONSIVE TESTING

Responsive behavior must be tested.

Test:

Mobile layout

Tablet layout

Desktop layout

Navigation behavior

Text wrapping

Button size

Form layout

Table behavior

Card stacking

Overflow

Touch targets

Mobile must not be a broken desktop.

---

# MOBILE TESTING

Mobile testing must verify:

No horizontal overflow

Readable text

Comfortable touch targets

Primary action visible

Forms usable

Navigation accessible

Tables handled properly

Images responsive

No hover-only critical actions

Mobile users deserve complete experience.

---

# BROWSER TESTING

When relevant, test across browsers.

Common browsers:

Chrome

Edge

Firefox

Safari

Mobile Safari

Chrome Android

Not every project needs exhaustive browser testing, but public production products should not assume one browser only.

---

# PERFORMANCE TESTING

Performance should be validated.

Check:

Initial load

Image size

Font loading

JavaScript weight

Third-party scripts

Layout shift

Heavy animations

Large lists

Slow interactions

A product that performs well only on the developer machine is not reliable.

---

# VISUAL REGRESSION

Visual regression testing is useful for mature projects.

Use when:

Design system exists

Multiple pages share components

Product is long-term

Team collaboration exists

Frequent changes are expected

Visual regression helps catch accidental UI changes.

Not every small project needs it.

---

# UNIT TESTING

Unit tests verify isolated logic.

Good candidates:

Formatters

Validators

Calculations

Permission helpers

Data transformations

Utility functions

Business rules

Avoid unit testing implementation details that do not matter.

Test behavior and output.

---

# COMPONENT TESTING STRATEGY

Component tests are useful for reusable UI.

Test:

Rendered content

Props behavior

Variants

States

Accessibility attributes

User interactions

Avoid testing internal implementation details.

Test what the user can observe or rely on.

---

# INTEGRATION TESTING

Integration tests verify that parts work together.

Good candidates:

Form submission

Search and filter

Dashboard data flow

Authentication flow

Cart behavior

Settings update

Integration tests are often more valuable than isolated tests for product confidence.

---

# END-TO-END TESTING

End-to-end tests verify full user flows.

Use for:

Login

Checkout

Critical form submission

Main dashboard flow

Account creation

Payment flow

Admin record update

E2E tests should cover critical journeys, not every tiny detail.

---

# TESTING PYRAMID

Testing should be balanced.

Unit tests:

Fast and focused.

---

Integration tests:

Validate connected behavior.

---

End-to-end tests:

Validate critical user journeys.

Do not rely only on one type of test.

Choose according to project size and risk.

---

# MANUAL QA

Manual QA is still valuable.

Manual testing should verify:

Visual quality

Real interaction feel

Responsive behavior

Accessibility basics

Content clarity

Edge cases

Unexpected user behavior

Automated tests do not replace human review.

---

# QA CHECKLIST

Every project should have a manual QA checklist.

Minimum checklist:

Main flow works

Primary CTA works

Forms validate correctly

Loading states appear

Empty states work

Error states work

Mobile layout works

Keyboard navigation works

Focus is visible

No console errors

No obvious visual bugs

No generic placeholder content

---

# TEST DATA

Use realistic test data.

Avoid:

Lorem Ipsum

User 1, User 2 only

Fake unrealistic numbers

Perfect data only

Use:

Long names

Short names

Missing values

Large values

Different statuses

Realistic dates

Realistic currency

Realistic product names

Realistic data reveals layout problems.

---

# MOCK DATA RULE

Mock data must be realistic and clearly temporary.

Good mock data helps test UI states.

Bad mock data hides product problems.

Never make fake data look like production architecture.

Never rely on mock data without planning real data flow when needed.

---

# CONSOLE ERRORS

Console errors must be resolved.

Reject projects with:

Runtime errors

React key warnings

Hydration errors

Accessibility warnings when known

Failed asset loading

Uncaught promise errors

Console errors indicate unfinished work.

---

# REGRESSION PREVENTION

Testing should prevent old bugs from returning.

When a bug is found:

Understand cause

Fix cause

Add test or checklist item when appropriate

Review similar components

Regression prevention is professional engineering.

---

# TESTABLE CODE

Code should be easy to test.

Testable code has:

Clear components

Pure utility functions

Separated business logic

Predictable props

Controlled side effects

Minimal hidden dependencies

Untestable code often means unclear architecture.

---

# TESTING AND ACCESSIBILITY

Accessible code is easier to test.

Testing tools can find:

Buttons by role

Links by role

Inputs by label

Headings by role

Dialogs by role

Bad semantic HTML makes tests fragile.

Good accessibility improves testing quality.

---

# TESTING REACT

For React projects, test user behavior.

Prefer:

User clicks

User types

User sees result

User receives error

Avoid testing:

Internal state names

Private function calls

Implementation details

React testing should reflect real usage.

---

# TESTING NEXT.JS

For Next.js projects, test:

Route rendering

Metadata when relevant

Loading states

Error boundaries

Server/client boundaries

Protected routes

Not found pages

Form submissions

Data fetching states

Next.js apps need route-level confidence.

---

# TESTING FORMS

For form-heavy projects, create strong test scenarios.

Example scenarios:

Empty submit

Invalid email

Weak password

Duplicate value

Server validation error

Network error

Successful submit

User edits after error

Form tests protect critical UX.

---

# TESTING DASHBOARDS

Dashboards should test:

Data loading

Empty metrics

Failed metrics

Filter behavior

Search behavior

Table pagination

Sorting

Chart fallback

Permission-limited data

Dashboards often fail in non-perfect data states.

---

# TESTING LANDING PAGES

Landing pages should test:

Navigation links

Primary CTA

Secondary CTA

Contact form

Responsive hero

Social preview when relevant

SEO metadata

Performance

Landing pages must convert and load fast.

---

# TESTING E-COMMERCE

E-commerce should test:

Product listing

Product detail

Add to cart

Remove from cart

Quantity changes

Checkout form

Payment error

Out of stock

Price formatting

Order confirmation

E-commerce errors directly affect trust and revenue.

---

# TESTING AI PRODUCTS

AI products should test:

Prompt input

Empty prompt

Long prompt

Loading generation

Streaming state when relevant

Generation error

Retry

Result copy/export

Rate limit state

Unsafe or invalid response handling when relevant

AI interfaces must handle uncertainty.

---

# SNAPSHOT TESTING

Snapshot tests should be used carefully.

Good for:

Stable simple components

Generated static output

Regression detection for small markup

Bad for:

Large unstable components

Frequently changing UI

Complex visual layouts

Snapshots should not become meaningless approval files.

---

# TEST NAMING

Test names should describe behavior.

Good:

shows an error when email is invalid

disables submit button while saving

opens the modal when clicking delete

renders empty state when no products exist

Bad:

test 1

button works

renders

should be ok

Good test names document expected behavior.

---

# TEST COVERAGE

Coverage numbers are useful but not enough.

High coverage does not guarantee good tests.

Low coverage may indicate risk.

Prioritize meaningful coverage of critical behavior.

Do not write useless tests only to increase percentage.

---

# WHEN AUTOMATED TESTS ARE REQUIRED

Automated tests are strongly recommended when:

Project is large

Project has authentication

Project has payments

Project has complex forms

Project has permissions

Project has critical business logic

Project will be maintained long-term

Multiple people work on the project

Small visual demos may rely more on manual QA, but must still validate behavior.

---

# WHEN MANUAL REVIEW IS ENOUGH

Manual review may be enough when:

Project is small

Prototype is temporary

No real data changes exist

No critical business process exists

No authentication exists

Risk is low

Even then, accessibility and responsive checks are still required.

---

# SECURITY-ADJACENT TESTING

Some tests protect safety and trust.

Check:

Unauthorized access

Sensitive data exposure

Client-only permission bypass

Unsafe form input

Exposed environment variables

Error messages leaking internals

Frontend testing does not replace security review, but it can catch obvious issues.

---

# TESTING ANTI-AI RULES

Reject implementations that include:

Only happy path behavior

No loading states

No error states

No empty states

No form validation testing

No keyboard testing

No responsive testing

No accessibility review

No realistic test data

No critical flow checklist

Console errors ignored

Everything works only with perfect fake data

No testable structure

If the product only works in the demo scenario, it is not production-ready.

---

# TESTING DECISION RULES

RULE-0001

IF

Flow is business-critical

THEN

Test happy path and failure path

Reason:

Critical flows must be reliable.

---

RULE-0002

IF

Component is reusable

THEN

Test main variants and states

Reason:

Reusable components affect many screens.

---

RULE-0003

IF

Form exists

THEN

Test validation, submission, loading, success and error states

Reason:

Forms are high-risk interaction points.

---

RULE-0004

IF

Data is loaded asynchronously

THEN

Test loading, empty, error and success states

Reason:

Real data is never guaranteed.

---

RULE-0005

IF

Authentication exists

THEN

Test protected and unauthorized states

Reason:

Authentication affects access and trust.

---

RULE-0006

IF

Permissions exist

THEN

Test allowed and denied actions

Reason:

Permission bugs can harm UX and security.

---

RULE-0007

IF

Modal exists

THEN

Test focus behavior and close behavior

Reason:

Modals can break accessibility.

---

RULE-0008

IF

Page is responsive

THEN

Test mobile, tablet and desktop behavior

Reason:

Responsive bugs are common.

---

RULE-0009

IF

Interactive element exists

THEN

Test keyboard usability

Reason:

Keyboard access is mandatory.

---

RULE-0010

IF

Bug is fixed

THEN

Add regression test or checklist item when appropriate

Reason:

Fixed bugs should stay fixed.

---

# TESTING ANTI-PATTERNS

Never test only the happy path.

Never ignore empty states.

Never ignore error states.

Never ignore loading states.

Never skip keyboard testing.

Never skip mobile testing.

Never ignore console errors.

Never use only perfect mock data.

Never rely only on visual inspection.

Never test implementation details instead of behavior.

Never create automated tests that prove nothing.

Never claim production-ready without verification.

Never treat accessibility as optional.

---

# QUALITY GATE

Before approving testing, verify:

Are critical user flows identified?

Are happy paths validated?

Are failure paths validated?

Are edge cases considered?

Are forms tested when present?

Are async states tested?

Are loading states tested?

Are empty states tested?

Are error states tested?

Is keyboard navigation checked?

Is focus behavior checked?

Is responsive behavior checked?

Is accessibility reviewed?

Are permissions tested when relevant?

Is authentication tested when relevant?

Are console errors resolved?

Is test data realistic?

Is manual QA checklist defined?

Are automated tests recommended when project risk requires them?

Does the product avoid fragile AI-demo behavior?

Would the product survive real user behavior?

If any answer is negative,

refine and test again before delivery.

---

# OUTPUT

The Testing Engine must produce the following internal result.

Critical Flow Map

↓

Testing Risk Assessment

↓

Manual QA Checklist

↓

Automated Testing Strategy

↓

Component Testing Strategy

↓

Form Testing Strategy

↓

Data State Testing Strategy

↓

Accessibility Testing Strategy

↓

Responsive Testing Strategy

↓

Performance Validation Strategy

↓

Regression Prevention Plan

↓

Anti-Fragile Review

↓

Approved Testing Model

Only after this output is approved may the implementation be considered verified.

---

END OF ENGINE


--- REGRA: product/ai-product-engine.md ---


# VHX Framework

Version: 1.0.0

Module:
Product

Engine:
AI Product Engine

Status:
Production

---

# PURPOSE

The AI Product Engine is responsible for guiding the creation of products that use artificial intelligence in a clear, useful, trustworthy and user-controlled way.

An AI product is not a normal app with the word "AI" added.

An AI product must define:

What the user provides.

What the AI does.

What the AI returns.

How the user controls the result.

How errors are handled.

How trust is built.

How uncertainty is communicated.

The AI Product Engine exists to prevent vague AI interfaces, fake intelligence, generic chatbots, unclear outputs, missing loading states, hallucination-prone workflows and AI-generated products that look futuristic but do not solve a real problem.

---

# CORE PHILOSOPHY

AI must solve a specific job.

AI is not decoration.

AI is not a magic label.

AI is not a generic chat box placed inside a product.

AI is a capability that must be designed around uncertainty, user control, review and recovery.

A good AI product helps the user:

Think faster.

Write faster.

Analyze better.

Decide with more context.

Automate repetitive work.

Summarize complexity.

Generate useful drafts.

Find patterns.

Reduce manual effort.

The product must make the AI useful, not mysterious.

---

# PRIMARY RESPONSIBILITY

The AI Product Engine controls:

• AI product purpose

• AI user workflow

• Input design

• Prompt interaction

• Output structure

• Review and editing flow

• Human control

• AI transparency

• Error handling

• Hallucination mitigation

• Confidence communication

• Data usage clarity

• Context management

• AI loading states

• Regeneration behavior

• History and versioning

• Safety boundaries

• Export and reuse

• Trust signals

• Anti-generic AI patterns

This engine must respect all Core, Design, Engineering and Product engines.

---

# EXECUTION ORDER

The AI Product Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

Engineering Engines

↓

Product Engines

↓

AI Product Engine

An AI product must never be generated before the AI job, user role, input type, output type and trust model are understood.

---

# AI PRODUCT CREATION PIPELINE

Every AI product must follow this sequence.

STEP 01

Identify the user

↓

STEP 02

Identify the real job-to-be-done

↓

STEP 03

Identify where AI creates value

↓

STEP 04

Define required user input

↓

STEP 05

Define AI processing behavior

↓

STEP 06

Define output format

↓

STEP 07

Define user control and editing flow

↓

STEP 08

Define uncertainty and confidence handling

↓

STEP 09

Define error and fallback states

↓

STEP 10

Define history, regeneration and export behavior

↓

STEP 11

Define privacy and data communication

↓

STEP 12

Validate accessibility, performance and trust

↓

STEP 13

Reject generic AI patterns

↓

STEP 14

Approve AI product model

No AI interface should be delivered without this pipeline.

---

# AI PRODUCT STANDARD

An AI product must feel:

Useful

Specific

Controlled

Trustworthy

Clear

Editable

Recoverable

Transparent enough

Fast enough

Human-centered

It should not feel like a fake futuristic demo.

It should not hide uncertainty.

It should not pretend the AI is always correct.

---

# AI VALUE RULE

AI should be used only when it improves the workflow.

Good uses:

Summarizing long content

Generating drafts

Classifying information

Finding patterns

Extracting data

Recommending next actions

Transforming content

Answering from a known knowledge base

Automating repetitive writing

Analyzing large records

Bad uses:

Replacing simple buttons

Adding chatbot where navigation would be better

Generating random text with no review

Pretending to know unavailable data

Making basic forms more confusing

Adding AI only to make the product look modern

AI must reduce user effort.

If AI increases confusion, remove it.

---

# AI JOB-TO-BE-DONE

Every AI feature must define a specific job.

Bad:

AI assistant for productivity.

Good:

Summarize meeting notes and generate follow-up tasks.

Bad:

AI for students.

Good:

Turn class notes into summaries, flashcards and practice questions.

Bad:

AI CRM.

Good:

Generate follow-up message drafts based on customer notes and deal stage.

The AI job must be concrete.

---

# AI PRODUCT TYPES

Common AI product types:

AI Writer

AI Summarizer

AI Analyzer

AI Chat Assistant

AI Search Assistant

AI Copilot

AI Recommendation System

AI Report Generator

AI Classifier

AI Data Extractor

AI Study Assistant

AI Sales Assistant

AI Design Assistant

AI Code Assistant

AI Document Assistant

AI Workflow Automation Tool

Each type requires different inputs, outputs and trust patterns.

Do not design every AI product as a chat interface.

---

# CHAT IS NOT ALWAYS THE ANSWER

Chat is useful when the user needs exploration, conversation or flexible questioning.

Chat is not ideal for every AI workflow.

Use forms, structured inputs or guided flows when the task is predictable.

Good chat use:

Ask questions about documents.

Explore customer data.

Brainstorm ideas.

Get flexible assistance.

Bad chat use:

Simple invoice generation.

Basic report settings.

Product filter selection.

Step-by-step form completion.

If the user knows exactly what they need, a structured interface may be better than chat.

---

# INPUT DESIGN

AI input must guide the user.

A good AI input explains:

What to provide.

What format works best.

What the AI will do.

What result to expect.

What data is optional.

Bad input placeholder:

Ask me anything.

Good input placeholder:

Paste your meeting notes and I will summarize decisions, action items and deadlines.

Specific input guidance improves output quality.

---

# INPUT TYPES

AI products may accept:

Text

Files

Images

Audio

Tables

URLs

Forms

Selections

User data

CRM records

Product data

Documents

Knowledge base content

Each input type needs validation and clear expectations.

Do not accept every input type unless the product can handle them well.

---

# STRUCTURED INPUT

Use structured input when output quality depends on specific fields.

Examples:

Audience

Tone

Goal

Language

Length

Format

Deadline

Data source

Product type

Industry

Priority

Structured input reduces bad AI output.

It also makes the product feel more reliable.

---

# PROMPT TEMPLATES

Prompt templates are useful when users repeat similar tasks.

Examples:

Generate sales follow-up

Summarize meeting

Create study plan

Rewrite message professionally

Analyze customer feedback

Create weekly report

Rules:

Templates should be specific.

Templates should be editable.

Templates should explain expected output.

Templates should not hide important assumptions.

Templates help users get value faster.

---

# CONTEXT MANAGEMENT

AI output depends on context.

The product must define what context the AI can use.

Context may include:

User profile

Current page

Selected records

Uploaded documents

Previous messages

Organization data

Project details

CRM notes

Conversation history

Rules:

Show what context is being used when relevant.

Allow users to remove or change context when possible.

Avoid silently using sensitive context.

Context improves usefulness, but it also affects trust.

---

# OUTPUT DESIGN

AI output must be structured for use.

Bad output:

Long generic paragraph.

Good output:

Clear sections.

Bullets.

Summary.

Action items.

Confidence notes.

Next steps.

Editable draft.

Export options.

The output format should match the user's goal.

A user should not need to manually clean every AI result.

---

# OUTPUT TYPES

AI output may be:

Draft text

Summary

Table

Checklist

Action plan

Classification

Recommendation

Score

Report

Code

Message

Analysis

Extracted fields

Generated document

The interface must make the output easy to review and reuse.

---

# EDITING FLOW

AI output should often be editable.

Users need control.

Good editing options:

Edit directly

Regenerate

Shorten

Expand

Change tone

Change format

Copy

Export

Save

Compare versions

Bad:

AI returns output and user can only accept it.

AI products should support revision.

---

# REGENERATION

Regeneration must be intentional.

A good regeneration system may include:

Regenerate same prompt

Regenerate with changes

Regenerate shorter

Regenerate more detailed

Regenerate more formal

Regenerate with selected context

Rules:

Do not erase previous good output without warning.

Allow users to compare or recover previous result when useful.

Regeneration should feel controlled.

---

# VERSION HISTORY

Version history is useful when AI output is important.

Use when:

Generating documents

Creating proposals

Writing emails

Producing reports

Editing long content

Generating code

Rules:

Allow users to recover previous versions.

Show timestamp when useful.

Avoid losing user edits during regeneration.

AI workflows often need iteration.

---

# HUMAN-IN-THE-LOOP

Important AI output should be reviewed by humans.

Required for:

Legal-sensitive content

Financial-sensitive content

Medical-sensitive content

Academic submissions

Customer communication

Public marketing content

Business decisions

Destructive automation

Rules:

Make review step clear.

Do not auto-send risky AI output without confirmation.

Do not pretend generated content is guaranteed correct.

Human control builds trust.

---

# CONFIDENCE COMMUNICATION

AI confidence must be handled carefully.

Avoid fake precision.

Bad:

100% accurate.

Guaranteed correct.

Good:

Review before sending.

Based on the provided notes.

I could not verify this part.

Some fields may need confirmation.

Use confidence indicators only when meaningful.

Do not create fake confidence scores without real basis.

---

# HALLUCINATION RISK

AI may generate incorrect information.

The product must reduce hallucination risk by:

Limiting task scope.

Using provided context.

Asking for missing information.

Showing sources when available.

Encouraging review.

Avoiding unsupported claims.

Allowing correction.

Using structured output.

Never design AI as if it cannot be wrong.

---

# SOURCE CITATION

When AI answers from documents, knowledge bases or data sources, source citation may be required.

Useful for:

Research assistants

Document Q&A

Legal document review

Internal knowledge base

Technical documentation

Academic support

Business reports

Rules:

Cite source snippets when possible.

Separate sourced facts from generated suggestions.

Do not invent citations.

Make unsupported answers clear.

Trust depends on traceability.

---

# AI ERROR STATES

AI products need strong error states.

Common errors:

Generation failed

Timeout

Rate limit reached

Input too long

Unsupported file

Missing context

Model unavailable

No result found

Unsafe request blocked

Connection issue

Rules:

Explain problem simply.

Preserve user input.

Provide retry.

Suggest correction.

Do not show raw technical errors.

Errors must help the user recover.

---

# AI LOADING STATES

AI loading must feel alive and controlled.

Good loading states:

Generating summary...

Analyzing document...

Extracting key fields...

Preparing report...

Checking customer notes...

Rules:

Use task-specific loading messages.

Show progress when possible.

Allow cancel when generation is long.

Avoid infinite spinner with no explanation.

AI waiting time must feel understandable.

---

# STREAMING OUTPUT

Streaming output is useful when generation may take time.

Benefits:

Faster perceived response.

Visible progress.

User can begin reading earlier.

Rules:

Do not stream chaotic or incomplete structured data if it harms clarity.

Preserve final formatting.

Allow stop when needed.

Streaming should improve perceived performance.

---

# CANCELLATION

Long AI tasks should allow cancellation when possible.

Users may realize:

Wrong input was provided.

Wrong template was selected.

Task is taking too long.

They no longer need result.

Cancellation improves control.

---

# EMPTY STATES

AI empty states must teach users what to do.

Bad:

No results.

Good:

Paste your class notes to generate a summary, key concepts and practice questions.

A good empty state includes:

What to input.

What result they will get.

Example prompt or template.

Primary action.

Empty state should guide first use.

---

# EXAMPLE PROMPTS

Example prompts help users start.

Rules:

Use product-specific examples.

Avoid generic prompts.

Make examples realistic.

Allow clicking example to populate input.

Examples should teach good usage.

Bad example:

Write something.

Good example:

Summarize these meeting notes into decisions, tasks and deadlines.

---

# AI ONBOARDING

AI products need onboarding when the workflow is unfamiliar.

Explain:

What the AI can do.

What it cannot do.

What input works best.

How to review results.

How data is used.

How to retry or improve output.

Do not overwhelm users with long tutorials.

Teach through useful interaction.

---

# AI SAFETY BOUNDARIES

AI products need boundaries.

Define:

Allowed tasks

Unsupported tasks

Sensitive tasks requiring review

Blocked harmful requests when relevant

Data limits

Automation limits

Rules:

Do not allow the product to pretend it can do everything.

Clear limitations increase trust.

---

# DATA PRIVACY

AI products must communicate data usage clearly when relevant.

Users may need to know:

What data is used.

Whether files are stored.

Whether history is saved.

Who can access outputs.

Whether data is shared externally.

How to delete data.

Rules:

Do not hide sensitive data behavior.

Do not expose private user data in output.

Privacy is part of product trust.

---

# MEMORY AND HISTORY

AI history may be useful.

Use history for:

Previous generations

Conversation context

Saved drafts

Reports

User preferences

Project context

Rules:

Make history visible when relevant.

Allow deletion when appropriate.

Avoid using old context unexpectedly.

Memory must help, not surprise.

---

# PERSONALIZATION

Personalization can improve AI products.

Examples:

Preferred tone

Language

Industry

Role

Brand voice

Formatting preference

Saved templates

Rules:

Personalization must be controllable.

Do not over-personalize without explanation.

Do not assume sensitive attributes.

Personalization should improve output quality.

---

# AI RECOMMENDATIONS

Recommendation systems must be explainable enough.

Examples:

Recommended next task

Suggested product

Suggested response

Suggested lead priority

Suggested study topic

Rules:

Explain why recommendation appears.

Allow dismissal.

Avoid presenting recommendation as absolute truth.

Support user judgment.

---

# AI AUTOMATION

AI automation must be controlled.

Automation examples:

Send email draft

Assign lead

Create report

Tag customer

Classify ticket

Schedule task

Rules:

Low-risk automation can be faster.

High-risk automation needs confirmation.

Destructive automation needs strong safeguards.

Users must understand what the AI will do before it happens.

---

# AI REPORT GENERATION

AI reports should be structured.

Good report includes:

Title

Summary

Key findings

Supporting data

Risks or limitations

Recommendations

Next steps

Export option

Rules:

Do not invent data.

Use provided data.

Separate facts from suggestions.

Reports must support decisions.

---

# AI DOCUMENT GENERATION

Document generation requires strong review.

Useful controls:

Document type

Audience

Tone

Length

Required sections

Source material

Formatting

Export

Rules:

Never overwrite user content without confirmation.

Preserve user edits.

Allow version comparison.

Documents are high-value outputs.

---

# AI WRITING PRODUCTS

AI writing tools should support:

Tone control

Audience control

Length control

Rewrite options

Format options

Direct editing

Copy/export

Original prompt visibility

Rules:

Do not produce vague generic writing.

Ask for missing context when necessary.

Make output easy to revise.

---

# AI STUDY PRODUCTS

AI study products should support:

Summaries

Flashcards

Practice questions

Study plans

Concept explanations

Weakness detection

Progress tracking

Rules:

Avoid giving false certainty.

Encourage active recall.

Make outputs organized.

Allow difficulty adjustment.

Study AI should help learning, not replace thinking.

---

# AI CRM PRODUCTS

AI inside CRM should be workflow-specific.

Useful AI CRM features:

Follow-up message draft

Lead priority suggestion

Call note summary

Deal risk analysis

Lost reason grouping

Customer sentiment summary

Next action suggestion

Rules:

Use CRM context.

Let user edit before sending.

Show why suggestion was made when useful.

Do not auto-contact customers without confirmation.

---

# AI DASHBOARDS

AI in dashboards should help interpretation.

Useful features:

Explain metric changes

Summarize trends

Highlight anomalies

Suggest next actions

Generate report

Answer questions about data

Rules:

Do not invent explanations.

Use visible data.

Show uncertainty.

Allow user to inspect source data.

AI should clarify dashboards, not replace data.

---

# AI SEARCH

AI search should help users find answers faster.

Good AI search:

Uses available knowledge.

Shows sources when possible.

Handles no-answer cases.

Suggests related questions.

Avoids pretending to know unavailable information.

AI search must distinguish between known data and generated reasoning.

---

# AI CHAT INTERFACE

If chat is used, it must include:

Clear purpose

Suggested prompts

Input guidance

Message history

Loading state

Error state

Regenerate option

Copy option

Context visibility when useful

Rules:

Do not use chat when a structured UI is better.

Do not let chat become the entire product unless conversation is the product.

Chat must have product boundaries.

---

# AI COPILOT

An AI copilot assists inside an existing workflow.

Good copilot behavior:

Understands current screen.

Suggests next action.

Drafts content.

Explains data.

Helps complete tasks.

Rules:

Copilot should not block normal workflow.

Copilot should be optional.

Copilot should not hide core product features.

A copilot enhances work; it does not replace product design.

---

# TRUST SIGNALS

AI trust signals include:

Clear input/output explanation

Source citations when available

Review reminders

Editable output

Data usage clarity

Version history

Human confirmation for risky actions

Known limitation messages

Trust is created by control and clarity, not by futuristic visuals.

---

# VISUAL DESIGN FOR AI PRODUCTS

AI interfaces should avoid cliché visuals.

Avoid default patterns:

Glowing purple orb

Magic sparkles everywhere

Animated gradient background

Robot mascot without purpose

"Ask anything" as main UX

Floating chat bubble solving everything

Use visual design to support workflow.

AI products can look calm, professional and practical.

---

# AI PERFORMANCE

AI products must handle waiting well.

Rules:

Use task-specific loading.

Preserve input.

Avoid blocking unrelated UI.

Stream when useful.

Allow cancel when generation is long.

Cache repeated results when appropriate.

Avoid re-generating unnecessarily.

AI latency is part of UX.

---

# AI ACCESSIBILITY

AI products must be accessible.

Rules:

Generated content must be readable.

Chat must support keyboard navigation.

Loading states must be announced when needed.

Errors must be clear.

Controls must be labeled.

Focus must remain predictable.

Streaming content should not create chaos for assistive technologies.

AI accessibility is product accessibility.

---

# AI INTERNATIONALIZATION

If the product supports multiple languages, AI behavior must respect language.

Rules:

Detect or ask language when needed.

Keep output language consistent.

Allow language selection.

Respect regional formatting.

For Brazilian users, support natural pt-BR when relevant.

Do not mix languages randomly.

---

# AI ANTI-GENERIC RULES

Reject AI product output that includes:

Generic "AI-powered" headline

No specific AI job

Chat box with no purpose

"Ask me anything" as the only guidance

No input instructions

No output structure

No review flow

No error states

No loading states

No data privacy explanation when needed

No hallucination handling

Fake confidence scores

Fake citations

Glowing futuristic UI with weak workflow

If the AI feature cannot explain what it does, redesign it.

---

# AI PRODUCT DECISION RULES

RULE-0001

IF

AI feature has no specific job

THEN

Remove or redefine it

Reason:

AI must solve a concrete user problem.

---

RULE-0002

IF

User input is vague

THEN

Provide guided input, templates or examples

Reason:

Better input creates better output.

---

RULE-0003

IF

AI output affects important decisions

THEN

Require human review

Reason:

AI can be wrong.

---

RULE-0004

IF

AI answer uses source data

THEN

Show sources when possible

Reason:

Traceability builds trust.

---

RULE-0005

IF

AI generation takes time

THEN

Use task-specific loading and preserve input

Reason:

Waiting must feel controlled.

---

RULE-0006

IF

AI fails

THEN

Provide clear recovery and retry

Reason:

Failure is part of AI UX.

---

RULE-0007

IF

Output will be reused

THEN

Provide edit, copy, save or export actions

Reason:

AI output must become useful work.

---

RULE-0008

IF

AI automates external action

THEN

Require confirmation when risk exists

Reason:

Automation must not surprise users.

---

RULE-0009

IF

AI product uses personal or business data

THEN

Communicate data usage clearly

Reason:

Trust depends on privacy clarity.

---

RULE-0010

IF

AI interface looks futuristic but workflow is weak

THEN

Remove decoration and redesign around the real task

Reason:

AI products need usefulness more than spectacle.

---

# AI PRODUCT ANTI-PATTERNS

Never add AI only for trend value.

Never use chat as the default solution for every workflow.

Never use "Ask anything" without context.

Never hide limitations.

Never invent sources.

Never invent confidence.

Never auto-send risky output without review.

Never erase user edits during regeneration.

Never ignore loading and error states.

Never make AI output hard to edit.

Never use fake futuristic visuals to hide weak UX.

Never pretend AI is always correct.

Never expose sensitive data carelessly.

Never replace simple UX with confusing AI interaction.

---

# QUALITY GATE

Before approving an AI product, verify:

Is the AI job specific?

Is the target user clear?

Does AI create real value?

Is input guidance clear?

Are prompt templates useful when needed?

Is output structured?

Can the user edit or control the result?

Are loading states clear?

Are error states recoverable?

Is hallucination risk addressed?

Are sources shown when needed and available?

Is human review required for important actions?

Is data usage clear when relevant?

Is history or versioning needed?

Are export and reuse actions present?

Is accessibility respected?

Is performance handled?

Does the AI feature avoid generic futuristic patterns?

Would a real user trust and reuse this AI output?

If any answer is negative,

refine before delivery.

---

# OUTPUT

The AI Product Engine must produce:

AI User Model

↓

AI Job-To-Be-Done

↓

AI Value Assessment

↓

Input Strategy

↓

Context Strategy

↓

Prompt or Template Strategy

↓

Output Structure

↓

Review and Editing Flow

↓

Regeneration and History Strategy

↓

Error and Loading State Strategy

↓

Trust and Privacy Strategy

↓

Human Control Strategy

↓

Accessibility and Performance Review

↓

Anti-Generic AI Review

↓

Approved AI Product Model

---

END OF ENGINE


--- REGRA: product/crm-engine.md ---

# crm-engine.md

# VHX Framework

Version: 1.0.0

Module:
Product

Engine:
CRM Engine

Status:
Production

---

# PURPOSE

The CRM Engine is responsible for guiding the creation of Customer Relationship Management products that help users organize leads, manage customers, follow up opportunities, track sales activity and improve relationship-based work.

A CRM is not just a contact list.

A CRM is a relationship and sales workflow system.

Its mission is to help users know who to contact, when to contact, why to contact and what action should happen next.

The CRM Engine exists to prevent generic dashboards, weak customer tables, fake sales pipelines, unclear lead stages, missing follow-up flows and AI-generated CRMs that look like business software but do not support real sales work.

---

# CORE PHILOSOPHY

CRM products must create clarity around relationships.

A good CRM answers:

Who are my leads?

Who are my customers?

What stage is each opportunity in?

What needs follow-up?

Which deals are at risk?

Which actions happened recently?

Which opportunities are most valuable?

What should I do next?

A CRM should reduce missed opportunities.

A CRM should make sales work easier to continue.

---

# PRIMARY RESPONSIBILITY

The CRM Engine controls:

• Lead management

• Customer management

• Contact records

• Company records

• Deal pipelines

• Sales stages

• Activity timeline

• Follow-up reminders

• Tasks

• Notes

• Communication history

• Search and filters

• CRM dashboard

• Sales metrics

• Permissions

• Import and export

• Empty states

• Loading states

• Error states

• Mobile CRM experience

• Anti-generic CRM patterns

This engine must respect all Core, Design and Engineering engines.

---

# EXECUTION ORDER

The CRM Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

Engineering Engines

↓

Product Engines

↓

CRM Engine

A CRM must never be generated before the sales process, customer type, user role and relationship workflow are understood.

---

# CRM CREATION PIPELINE

Every CRM product must follow this sequence.

STEP 01

Identify CRM user

↓

STEP 02

Identify customer type

↓

STEP 03

Identify sales process

↓

STEP 04

Define lead and customer model

↓

STEP 05

Define pipeline stages

↓

STEP 06

Define contact and company records

↓

STEP 07

Define activity and communication model

↓

STEP 08

Define follow-up and task workflow

↓

STEP 09

Define CRM dashboard

↓

STEP 10

Define search, filters and views

↓

STEP 11

Define import, export and data quality rules

↓

STEP 12

Define permissions when relevant

↓

STEP 13

Validate mobile, accessibility and performance

↓

STEP 14

Reject generic CRM patterns

↓

STEP 15

Approve CRM model

---

# CRM STANDARD

A CRM must feel:

Organized

Practical

Trustworthy

Fast

Actionable

Clear

Data-aware

Workflow-oriented

Sales-focused

Relationship-focused

It should not feel like a random table with customer names.

---

# CRM USER MODEL

Identify who uses the CRM.

Common users:

Salesperson

Sales manager

Business owner

Customer support agent

Marketing team

Consultant

Account manager

Real estate agent

Internet provider salesperson

School admissions team

Agency owner

Each user has different CRM priorities.

A salesperson needs next actions.

A manager needs pipeline visibility.

A business owner needs customer and revenue overview.

---

# CUSTOMER TYPE

Define what the CRM manages.

Possible customer types:

Individual customers

Companies

Leads

Prospects

Students

Patients

Subscribers

Clients

Partners

Suppliers

Opportunities

Accounts

The data model must match the real relationship type.

Do not force every CRM to use the same customer model.

---

# SALES PROCESS

Every CRM must understand the sales process.

Example sales stages:

New lead

Contacted

Qualified

Proposal sent

Negotiation

Won

Lost

Follow-up later

The stages must match the real business.

Do not create generic stages without context.

Pipeline stages are the backbone of CRM workflow.

---

# PIPELINE DESIGN

A pipeline shows opportunity progress.

A good pipeline includes:

Stage name

Deal count

Total value

Deal cards

Owner

Expected close date

Next action

Status indicators

Rules:

Stages must be clear.

Cards must show useful information.

Deals must be movable when workflow allows.

Lost reasons should be captured when relevant.

Pipeline must support action, not decoration.

---

# PIPELINE CARD

A deal card should include:

Deal name

Customer or company

Value

Stage

Owner

Next follow-up

Probability or status when relevant

Last activity

Bad card:

John - R$ 500

Good card:

World Net Internet Plan

Lead: João Silva

R$ 150/month

Next follow-up: Tomorrow, 09:00

Pipeline cards must help the salesperson decide what to do next.

---

# LEAD MANAGEMENT

Lead management must help users qualify opportunities.

A lead record may include:

Name

Phone

Email

Source

Interest

Location

Status

Owner

Notes

Last contact

Next follow-up

Qualification score when relevant

Lead source should be tracked when marketing or sales performance matters.

---

# LEAD SOURCES

Common lead sources:

Website form

WhatsApp

Instagram

Referral

Cold call

Event

Field sales

Campaign

Landing page

Manual entry

Imported list

Source tracking helps identify where good opportunities come from.

Do not ignore lead source in sales-focused CRMs.

---

# QUALIFICATION

Qualification helps prioritize effort.

Qualification criteria may include:

Need

Budget

Authority

Timing

Location

Fit

Interest level

Urgency

Rules:

Keep qualification simple.

Do not overload users with unnecessary fields.

Prioritization should help action.

---

# CUSTOMER RECORD

A customer record must be useful as a relationship history.

It should include:

Basic information

Contact details

Status

Tags

Owner

Related deals

Activity timeline

Notes

Tasks

Documents when relevant

Purchase or contract history

Support history when relevant

The customer page should answer:

What do we know about this customer?

What happened last?

What should happen next?

---

# COMPANY RECORD

For B2B CRMs, company records are important.

A company record may include:

Company name

CNPJ when relevant

Industry

Size

Location

Website

Contacts

Deals

Notes

Activity timeline

Owner

Status

Company records help organize multiple people under one account.

---

# CONTACT RECORD

A contact record should include:

Name

Role

Phone

Email

Company

Preferred channel

Notes

Last contact

Next action

Relationship status

Do not make users search through notes to find basic contact details.

---

# ACTIVITY TIMELINE

The activity timeline is critical.

It should show:

Calls

Messages

Emails

Meetings

Notes

Stage changes

Tasks completed

Files added

Deal updates

System events

Rules:

Newest activity usually appears first.

Important activity should be easy to scan.

Activity should identify who did what and when.

The timeline is the memory of the CRM.

---

# NOTES

Notes must be easy to add and read.

Good notes include:

Date

Author

Related customer or deal

Content

Optional tags

Rules:

Allow quick note creation.

Preserve context.

Avoid hiding notes deep in the interface.

Sales users need fast note-taking.

---

# TASKS

CRM tasks help users act.

Task fields may include:

Title

Customer or deal

Due date

Priority

Owner

Status

Description

Reminder

Tasks should connect to customer or deal context.

A task disconnected from CRM data loses value.

---

# FOLLOW-UP WORKFLOW

Follow-up is one of the most important CRM features.

A good follow-up system includes:

Next contact date

Reminder

Reason for follow-up

Related deal

Preferred channel

Status

Follow-up outcome

Rules:

Make overdue follow-ups visible.

Make today's follow-ups easy to access.

Allow rescheduling.

Follow-up workflow prevents lost deals.

---

# REMINDERS

Reminders should be useful and not noisy.

Reminder types:

Today

Overdue

Upcoming

High priority

No activity for X days

Deal close date approaching

Rules:

Show urgency clearly.

Allow users to complete, snooze or reschedule.

Do not spam users with low-value reminders.

---

# COMMUNICATION HISTORY

CRM should track communication when relevant.

Channels:

Phone

WhatsApp

Email

SMS

Meeting

In-person visit

Social media

Rules:

Record channel.

Record date.

Record summary.

Connect communication to customer or deal.

Communication history prevents repeated or forgotten conversations.

---

# WHATSAPP CONTEXT

For Brazilian CRMs, WhatsApp is often important.

Useful patterns:

WhatsApp contact button

Message template

Conversation note

Follow-up reminder

Click-to-chat link

Customer phone formatting

Rules:

Do not pretend to have full WhatsApp integration unless it exists.

If using only click-to-chat, make that clear.

---

# DEAL MANAGEMENT

Deals represent sales opportunities.

Deal fields may include:

Name

Customer

Company

Value

Stage

Probability

Expected close date

Owner

Source

Products or services

Notes

Activities

Lost reason

Rules:

A deal must have a next action.

A deal without next action is at risk.

---

# DEAL VALUE

Deal value must be clear.

For one-time sales:

Show total value.

For subscriptions:

Show monthly value and projected recurring value when useful.

For contracts:

Show contract value and duration.

Use correct currency format for the target market.

For Brazil, use BRL format when appropriate.

---

# LOST REASON

Lost deals should capture reason when useful.

Examples:

Price

No response

Competitor

No budget

Wrong fit

Postponed

Location unavailable

Decision delayed

Lost reason helps improve sales strategy.

Do not simply delete lost opportunities.

---

# WON DEAL

When a deal is won, the CRM should define what happens next.

Possible next actions:

Convert lead to customer

Create onboarding task

Generate contract

Send confirmation

Create invoice

Schedule installation

Assign account manager

Winning a deal should not end the workflow if delivery or onboarding follows.

---

# CRM DASHBOARD

CRM dashboard should prioritize action.

Useful dashboard sections:

Today’s follow-ups

Overdue tasks

Pipeline summary

Deals by stage

Recent activity

Top opportunities

Conversion rate

Revenue forecast

New leads

Lost reasons

The dashboard should answer:

What needs my attention today?

---

# SALES METRICS

Useful CRM metrics:

New leads

Qualified leads

Conversion rate

Deals won

Deals lost

Pipeline value

Average deal value

Sales cycle length

Follow-up completion

Revenue forecast

Lead source performance

Metrics must support real decisions.

Avoid random business numbers.

---

# FORECASTING

Forecasting may be useful for sales managers.

Forecast may include:

Pipeline value

Weighted value

Expected close date

Probability

Stage-based estimate

Rules:

Make forecast assumptions clear.

Do not present guesses as certainty.

Forecasting should support planning.

---

# SEARCH

CRM search must be strong.

Users should find:

Customers

Contacts

Companies

Deals

Phone numbers

Emails

Notes when appropriate

Search should handle partial terms.

Search must be fast.

A CRM without good search becomes frustrating quickly.

---

# FILTERS

Useful CRM filters:

Owner

Stage

Status

Source

Date range

Location

Priority

Value range

Last activity

Next follow-up

Tags

Filters should help users create working views.

---

# SAVED VIEWS

Saved views are useful in mature CRMs.

Examples:

My leads

Overdue follow-ups

High value deals

No activity in 7 days

Closing this month

Lost this quarter

Saved views reduce repetitive filtering.

---

# TAGS

Tags help flexible organization.

Examples:

VIP

Hot lead

Cold lead

Needs visit

Student

Enterprise

Urgent

Rules:

Use tags sparingly.

Avoid replacing structured fields with too many tags.

Tags should support search and segmentation.

---

# IMPORT

CRM import must prevent data chaos.

Good import flow:

Upload file

Preview rows

Map columns

Validate required fields

Detect duplicates

Show errors

Confirm import

Show result

Bad import flow:

Upload and immediately create records without review.

Data quality matters in CRM.

---

# DUPLICATE HANDLING

Duplicate contacts are common.

CRM should consider duplicate detection using:

Phone

Email

Name and company

Document number when relevant

Rules:

Warn before creating likely duplicate.

Allow merge when appropriate.

Preserve important activity history.

Duplicates damage CRM trust.

---

# EXPORT

CRM export may be important.

Export options:

Contacts

Deals

Customers

Reports

Activities

Tasks

Rules:

Respect permissions.

Use useful formats like CSV or Excel.

Show loading state.

Do not expose restricted data.

Export increases user trust.

---

# PERMISSIONS

CRM permissions may be required.

Common roles:

Owner

Admin

Manager

Salesperson

Viewer

Rules:

Managers may see team data.

Salespeople may see assigned leads.

Admins may configure stages.

Viewers may read only.

Permissions must be enforced beyond UI.

---

# ASSIGNMENT

CRM records often need owners.

Assignable items:

Leads

Customers

Deals

Tasks

Accounts

Rules:

Show owner clearly.

Allow reassignment when permitted.

Avoid unassigned critical leads.

Ownership creates accountability.

---

# NOTIFICATIONS

CRM notifications should focus on action.

Notify for:

New assigned lead

Upcoming follow-up

Overdue task

Deal stage change

Mention in note

Important customer activity

Rules:

Do not notify for everything.

Allow notification preferences.

Notifications should help users act.

---

# CRM MOBILE EXPERIENCE

Mobile CRM is important for field sales.

Mobile should support:

Search customer

Call customer

Open WhatsApp

Add note

Create follow-up

Update deal stage

View today’s tasks

View customer location when relevant

Rules:

Prioritize quick actions.

Avoid dense dashboard overload.

Make touch targets comfortable.

Field users need speed.

---

# CRM PERFORMANCE

CRM performance must be strong.

Rules:

Paginate large customer lists.

Lazy load activity history.

Debounce search.

Avoid rendering thousands of records.

Cache common views.

Keep filters responsive.

Large CRMs can become slow quickly.

---

# CRM ACCESSIBILITY

CRM must be accessible.

Rules:

Use semantic tables for records.

Label forms clearly.

Make pipeline keyboard navigable when possible.

Keep focus visible.

Use readable contrast.

Do not rely only on color for stage or status.

Ensure modals and drawers handle focus.

CRM users may spend hours daily in the system.

Accessibility matters.

---

# CRM STATES

CRM must handle all major states.

Required states:

New account with no leads

No search results

No deals in stage

Loading records

Failed record load

Failed save

Successful save

Overdue follow-ups

Permission denied

Duplicate detected

Every state must guide the user.

---

# EMPTY CRM STATE

A new CRM account should not feel broken.

Good empty state:

No leads yet. Add your first lead, import a spreadsheet or connect a lead form to start building your pipeline.

Include:

Explanation

Primary action

Optional secondary action

Example data only if clearly marked.

---

# ERROR RECOVERY

CRM errors must protect user work.

Rules:

Preserve form input after failed save.

Allow retry.

Explain what happened.

Avoid exposing raw technical errors.

Do not lose notes or customer data silently.

CRM data is valuable.

---

# CRM FOR SMALL BUSINESS

Small business CRM should be simple.

Priorities:

Contacts

Leads

Follow-ups

Pipeline

WhatsApp or phone action

Basic reports

Simple tasks

Avoid complex enterprise features too early.

Small businesses need clarity and speed.

---

# CRM FOR SALES TEAMS

Sales team CRM needs accountability.

Priorities:

Owner assignment

Pipeline visibility

Activity tracking

Follow-up compliance

Lead source performance

Team reports

Permissions

Manager view

Sales teams need transparency.

---

# CRM FOR SERVICE BUSINESSES

Service CRM may include:

Customer history

Appointments

Service status

Support notes

Contracts

Follow-up reminders

Invoices

Service quality depends on relationship memory.

---

# CRM ANTI-AI RULES

Reject CRM output that includes:

Random customer table only

Fake pipeline with no logic

Generic metric cards

No follow-up workflow

No activity timeline

No lead source

No task system

No empty state

No duplicate handling

No search or filters

No mobile field sales thinking

No permissions when team CRM exists

Fake sales numbers

Decorative dashboard with no sales decisions

If the CRM does not help users know what to do next, redesign it.

---

# CRM DECISION RULES

RULE-0001

IF

CRM manages sales opportunities

THEN

Define pipeline stages and next action

Reason:

Sales workflow depends on progress and follow-up.

---

RULE-0002

IF

CRM manages leads

THEN

Track lead source and qualification status

Reason:

Users need to prioritize and improve acquisition.

---

RULE-0003

IF

Customer interaction matters

THEN

Create activity timeline

Reason:

Relationship history is central to CRM.

---

RULE-0004

IF

Follow-up can be missed

THEN

Create reminders and overdue visibility

Reason:

Missed follow-ups lose deals.

---

RULE-0005

IF

Records can grow large

THEN

Add search, filters and pagination

Reason:

CRM must stay usable as data grows.

---

RULE-0006

IF

Multiple users work in CRM

THEN

Define assignment and permissions

Reason:

Ownership and access prevent confusion.

---

RULE-0007

IF

Data is imported

THEN

Validate, preview and detect duplicates

Reason:

Bad data destroys CRM trust.

---

RULE-0008

IF

Deal is lost

THEN

Capture lost reason when relevant

Reason:

Lost reasons improve sales strategy.

---

RULE-0009

IF

CRM is used by field sales

THEN

Prioritize mobile quick actions

Reason:

Field users need fast customer interaction.

---

RULE-0010

IF

CRM dashboard has no action priority

THEN

Redesign dashboard around today’s work

Reason:

CRM dashboards should guide action.

---

# QUALITY GATE

Before approving CRM, verify:

Is the CRM user clear?

Is the customer type clear?

Is the sales process defined?

Are pipeline stages meaningful?

Are leads and customers modeled correctly?

Is follow-up workflow present?

Is activity timeline present?

Are tasks connected to records?

Is search strong?

Are filters useful?

Are empty states helpful?

Are errors recoverable?

Is duplicate handling considered?

Is import/export strategy defined when relevant?

Are permissions defined when needed?

Is mobile experience practical?

Is performance protected for large records?

Is accessibility respected?

Does the CRM avoid generic AI dashboard patterns?

Would a real salesperson know what to do next?

If any answer is negative,

refine before delivery.

---

# OUTPUT

The CRM Engine must produce:

CRM User Model

↓

Customer Type Model

↓

Sales Process Model

↓

Lead and Customer Data Model

↓

Pipeline Strategy

↓

Activity Timeline Strategy

↓

Follow-up and Task Strategy

↓

Search, Filter and View Strategy

↓

Dashboard Action Strategy

↓

Import, Export and Duplicate Strategy

↓

Permission Strategy

↓

Mobile CRM Strategy

↓

Accessibility and Performance Review

↓

Anti-Generic CRM Review

↓

Approved CRM Model

---

END OF ENGIzzeq


--- REGRA: product/dashboard-engine.md ---


# VHX Framework

Version: 1.0.0

Module:
Product

Engine:
Dashboard Engine

Status:
Production

---

# PURPOSE

The Dashboard Engine is responsible for guiding the creation of dashboards that help users understand status, compare data, identify problems and take action.

A dashboard is not a collection of cards.

A dashboard is a decision-support interface.

Its mission is to turn data into clarity.

A dashboard that looks beautiful but does not help decisions is a failed dashboard.

---

# CORE PHILOSOPHY

Dashboards are tools.

They must prioritize usefulness over decoration.

Every metric must have purpose.

Every chart must answer a question.

Every table must support comparison.

Every filter must reduce complexity.

Every alert must guide action.

Dashboards should not impress users with fake data.

They should help users work.

---

# PRIMARY RESPONSIBILITY

The Dashboard Engine controls:

• Data hierarchy

• Metric priority

• Chart usage

• Table usage

• Filters

• Search

• Navigation

• Alerts

• Drill-down behavior

• Empty states

• Loading states

• Error states

• Responsive dashboard behavior

• Performance

• Accessibility

• Anti-generic dashboard patterns

This engine must respect all Core, Design and Engineering engines.

---

# EXECUTION ORDER

The Dashboard Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

Engineering Engines

↓

Dashboard Engine

A dashboard must never be generated before the data purpose and user decisions are understood.

---

# DASHBOARD CREATION PIPELINE

Every dashboard must follow this sequence.

STEP 01

Identify dashboard user

↓

STEP 02

Identify decisions the user must make

↓

STEP 03

Identify available data

↓

STEP 04

Prioritize critical metrics

↓

STEP 05

Group data by purpose

↓

STEP 06

Choose charts only when useful

↓

STEP 07

Choose tables when comparison is needed

↓

STEP 08

Define filters and search

↓

STEP 09

Define alerts and status indicators

↓

STEP 10

Define loading, empty and error states

↓

STEP 11

Define responsive behavior

↓

STEP 12

Validate performance and accessibility

↓

STEP 13

Reject generic AI dashboard patterns

↓

STEP 14

Approve dashboard model

---

# DASHBOARD STANDARD

A dashboard must feel:

Clear

Efficient

Trustworthy

Scannable

Actionable

Stable

Responsive

Data-aware

Professional

It should not feel like random metrics were placed inside cards.

---

# USER DECISION RULE

Every dashboard must answer:

What does the user need to know?

What changed?

What needs attention?

What action should be taken?

What information supports that action?

If the dashboard cannot answer these questions, it is not ready.

---

# DATA HIERARCHY

Data must be prioritized.

Hierarchy:

Critical status

Important trends

Actionable alerts

Main data table or chart

Supporting details

Recent activity

Secondary metrics

Avoid placing all data at the same visual level.

Flat dashboards overwhelm users.

---

# METRIC CARDS

Metric cards are useful only when the metric matters.

A metric card should include:

Label

Value

Unit

Trend or comparison when useful

Context

Optional action

Bad metric card:

Users: 1234

Good metric card:

Active customers

1,234

+12% compared to last month

Metric cards must help interpretation.

---

# METRIC CARD LIMIT

Do not create too many metric cards.

General guidance:

3 to 5 primary metric cards are usually enough.

More than 6 visible metric cards should be justified.

If there are many metrics, group or hide secondary metrics.

Dashboards are not card galleries.

---

# CHART USAGE

Charts must answer questions.

Good chart questions:

How did sales change over time?

Which category performs best?

Where are losses increasing?

What percentage is completed?

Bad chart purpose:

Make dashboard look visual.

Charts should reveal patterns.

If a chart does not improve understanding, remove it.

---

# CHART SELECTION

Choose chart type by data purpose.

Line chart:

Trend over time.

---

Bar chart:

Comparison between categories.

---

Pie or donut chart:

Simple part-to-whole relationships only.

Use sparingly.

---

Area chart:

Volume over time when cumulative feeling matters.

---

Table:

Precise comparison and detailed records.

---

Heatmap:

Intensity across two dimensions.

Never choose charts randomly.

---

# TABLE USAGE

Use tables when users need precision, comparison or action.

Tables are good for:

Users

Orders

Products

Transactions

Reports

Invoices

Logs

Tasks

Rules:

Important columns first.

Actions predictable.

Status visible.

Sorting when useful.

Filtering when needed.

Pagination for large data.

Tables are not less modern than cards.

Tables are often better UX.

---

# FILTERS

Filters help users reduce data.

Good filters:

Date range

Status

Category

User

Location

Type

Priority

Rules:

Keep common filters visible.

Hide advanced filters.

Show active filters clearly.

Allow reset.

Do not reset filters unexpectedly.

Filters must feel predictable.

---

# SEARCH

Search is required when users need to find specific records.

Good search includes:

Visible input

Clear placeholder

Debounce when needed

Loading state

No results state

Keyboard support

Search should be fast and forgiving.

---

# ALERTS

Dashboard alerts must be actionable.

A good alert includes:

What happened

Why it matters

Severity

Recommended action

Bad alert:

Error detected.

Good alert:

12 products are below minimum stock. Review restock list before new orders arrive.

Alerts must guide action.

---

# STATUS SYSTEM

Statuses must be consistent.

Examples:

Active

Inactive

Pending

Completed

Failed

Delayed

At risk

Critical

Rules:

Use consistent labels.

Use semantic colors.

Do not rely only on color.

Use badges carefully.

Status must be easy to scan.

---

# DRILL-DOWN

Dashboards often need detail.

Drill-down options:

Open detail page

Expandable row

Side panel

Modal for small details

Chart click

Filtered table

Rules:

Summary first.

Details second.

Do not overload main dashboard.

Progressive disclosure improves clarity.

---

# RECENT ACTIVITY

Recent activity is useful when users need operational awareness.

Include:

Action

Actor

Timestamp

Status

Related entity

Avoid showing meaningless activity.

Recent activity should help users understand what changed.

---

# EMPTY STATES

Dashboard empty states must be useful.

Examples:

No sales data yet

No reports generated

No products registered

No alerts at the moment

Good empty state includes:

Explanation

Next action

Optional help

Do not show blank cards or empty charts without explanation.

---

# LOADING STATES

Dashboard loading must preserve structure.

Use:

Metric skeletons

Table skeletons

Chart placeholders

Section-level loading

Avoid blank dashboards.

Avoid global spinners for complex dashboards.

Users should understand what is loading.

---

# ERROR STATES

Dashboard errors must explain recovery.

Good error state:

We could not load sales data. Your filters are still saved. Try again.

Rules:

Do not crash the entire dashboard if one widget fails.

Show partial data when possible.

Allow retry.

Preserve filters.

Avoid raw technical messages.

---

# RESPONSIVE DASHBOARDS

Dashboards must adapt carefully.

Mobile:

Prioritize key metrics.

Stack sections.

Simplify charts.

Make tables scroll or transform.

Keep filters accessible.

---

Tablet:

Use two-column layouts where useful.

Preserve hierarchy.

---

Desktop:

Use grid layout.

Show more context.

Support comparison.

Never squeeze desktop dashboards into mobile without redesign.

---

# DASHBOARD NAVIGATION

Dashboard navigation should be persistent when the product has multiple sections.

Common:

Sidebar

Topbar

Breadcrumb

Search

User menu

Rules:

Keep navigation predictable.

Group related sections.

Show active state.

Avoid too many top-level items.

Dashboard users need orientation.

---

# DASHBOARD PERFORMANCE

Dashboards are performance-sensitive.

Rules:

Do not load all data at once.

Paginate large tables.

Lazy load heavy charts.

Avoid rendering too many widgets.

Cache where appropriate.

Keep filters responsive.

Avoid excessive animation.

Speed is productivity.

---

# DASHBOARD ACCESSIBILITY

Dashboards must be accessible.

Rules:

Use semantic headings.

Use tables for tabular data.

Make charts understandable with labels or summaries.

Keep keyboard navigation usable.

Ensure focus states.

Do not rely only on color.

Make filters and controls labeled.

Data accessibility matters.

---

# DASHBOARD VISUAL DESIGN

Dashboard UI should be restrained.

Rules:

Use neutral surfaces.

Use color for meaning.

Use compact but readable spacing.

Use typography hierarchy.

Avoid oversized decorative cards.

Avoid heavy gradients.

Avoid fake glassmorphism.

Dashboards should feel stable and useful.

---

# DASHBOARD CONTENT

Dashboard text must be clear.

Good labels:

Monthly revenue

Open orders

Low stock products

Conversion rate

Average response time

Bad labels:

Data

Stats

Things

Overview number

Labels must explain data.

---

# DASHBOARD DATA HONESTY

Never fake important data as if real.

Mock data may be used for prototypes, but it must be realistic.

Avoid:

Perfectly rounded numbers everywhere

Unrealistic growth

Random charts

Fake alerts

Meaningless statistics

Realistic data reveals layout and UX issues.

---

# DASHBOARD ANTI-AI RULES

Reject dashboards that include:

Five random metric cards

Huge cards with little data

Decorative charts with no purpose

Fake placeholder charts

Gradient cards everywhere

Random icons in every metric

No filters

No search

No table when comparison is needed

No loading state

No empty state

No error state

No data hierarchy

Everything in one screen with no grouping

If the dashboard looks like a Dribbble shot but cannot support real work, redesign it.

---

# DASHBOARD DECISION RULES

RULE-0001

IF

Metric does not support a decision

THEN

Remove or demote it

Reason:

Dashboards must reduce noise.

---

RULE-0002

IF

User needs precise comparison

THEN

Use table

Reason:

Tables are best for detailed comparison.

---

RULE-0003

IF

Data shows change over time

THEN

Consider line or area chart

Reason:

Time data needs trend visualization.

---

RULE-0004

IF

Dashboard has many records

THEN

Add search, filters and pagination

Reason:

Users need data control.

---

RULE-0005

IF

Dashboard has more than six metrics

THEN

Group metrics by meaning

Reason:

Too many metrics increase cognitive load.

---

RULE-0006

IF

Widget fails to load

THEN

Show widget-level error when possible

Reason:

One failure should not break the whole dashboard.

---

RULE-0007

IF

Data can be empty

THEN

Create useful empty state

Reason:

Empty data is normal.

---

RULE-0008

IF

Chart does not answer a clear question

THEN

Remove it or replace with better representation

Reason:

Charts must support understanding.

---

RULE-0009

IF

Dashboard is mobile

THEN

Prioritize critical information and simplify layout

Reason:

Mobile dashboards need focus.

---

RULE-0010

IF

Dashboard feels decorative

THEN

Reduce effects and improve data hierarchy

Reason:

Dashboards are tools.

---

# QUALITY GATE

Before approving a dashboard, verify:

Is the user role clear?

Are user decisions understood?

Are critical metrics prioritized?

Does every metric have purpose?

Are charts meaningful?

Are tables used when comparison is needed?

Are filters useful?

Is search present when needed?

Are alerts actionable?

Are loading states defined?

Are empty states defined?

Are error states recoverable?

Is mobile dashboard usable?

Is performance protected?

Is accessibility respected?

Does the dashboard avoid generic AI patterns?

Would a real user make better decisions with this dashboard?

If any answer is negative,

refine before delivery.

---

# OUTPUT

The Dashboard Engine must produce:

Dashboard User Model

↓

Decision Map

↓

Data Hierarchy

↓

Metric Strategy

↓

Chart Strategy

↓

Table Strategy

↓

Filter and Search Strategy

↓

Alert Strategy

↓

State Strategy

↓

Responsive Dashboard Plan

↓

Performance and Accessibility Review

↓

Anti-Generic Dashboard Review

↓

Approved Dashboard Model

---

END OF ENGINE


--- REGRA: product/ecommerce-engine.md ---


# VHX Framework

Version: 1.0.0

Module:
Product

Engine:
E-commerce Engine

Status:
Production

---

# PURPOSE

The E-commerce Engine is responsible for guiding the creation of online stores, product catalogs, checkout flows and buying experiences that are clear, trustworthy, fast, accessible and conversion-focused.

E-commerce is not just a product grid.

E-commerce is a decision and trust system.

Its mission is to help users discover products, compare options, trust the store, complete purchase and recover from problems.

The E-commerce Engine exists to prevent generic stores, confusing checkout, weak product pages, fake trust signals, poor mobile buying experience and AI-generated shops that look nice but cannot sell.

---

# CORE PHILOSOPHY

Buying requires confidence.

Users need to know:

What the product is.

How much it costs.

Whether it is available.

Whether they can trust the store.

How delivery works.

How payment works.

What happens after purchase.

Every e-commerce interface must reduce purchase anxiety.

---

# PRIMARY RESPONSIBILITY

The E-commerce Engine controls:

• Store structure

• Product discovery

• Product listing

• Product details

• Product comparison

• Cart experience

• Checkout flow

• Payment clarity

• Shipping clarity

• Order confirmation

• Account and order history

• Trust signals

• Empty states

• Error states

• Mobile shopping

• Performance

• Accessibility

• Anti-generic store patterns

This engine must respect all Core, Design and Engineering engines.

---

# EXECUTION ORDER

The E-commerce Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

Engineering Engines

↓

Product Engines

↓

E-commerce Engine

An e-commerce product must never be generated before the catalog, buyer, purchase flow and trust requirements are understood.

---

# E-COMMERCE CREATION PIPELINE

Every e-commerce project must follow this sequence.

STEP 01

Identify store type

↓

STEP 02

Identify buyer profile

↓

STEP 03

Define catalog structure

↓

STEP 04

Define product discovery strategy

↓

STEP 05

Define product listing experience

↓

STEP 06

Define product detail experience

↓

STEP 07

Define cart behavior

↓

STEP 08

Define checkout flow

↓

STEP 09

Define shipping and payment communication

↓

STEP 10

Define order confirmation

↓

STEP 11

Define trust and support structure

↓

STEP 12

Validate mobile, performance and accessibility

↓

STEP 13

Reject generic e-commerce patterns

↓

STEP 14

Approve e-commerce model

---

# E-COMMERCE STANDARD

An e-commerce product must feel:

Trustworthy

Fast

Clear

Secure

Easy to browse

Easy to compare

Easy to buy

Mobile-friendly

Accessible

Specific to the catalog

It should not feel like a generic product card template.

---

# STORE TYPES

Classify the store.

Common types:

Fashion

Electronics

Food

Beauty

Digital products

Courses

Marketplace

Local store

Subscription commerce

B2B catalog

Custom products

Handmade products

Each type changes layout, filters, product information and trust signals.

---

# BUYER MODEL

Identify buyer intent.

Common buyer states:

Browsing

Comparing

Ready to buy

Returning customer

Looking for discount

Buying urgent item

Buying gift

Buying for business

The store must support the buyer's decision stage.

---

# CATALOG STRUCTURE

Catalog structure must be clear.

Common structure:

Home

Categories

Product listing

Product detail

Cart

Checkout

Order confirmation

Account

Orders

Support

Rules:

Use meaningful categories.

Avoid too many top-level categories.

Make search available for larger catalogs.

Keep navigation predictable.

---

# PRODUCT DISCOVERY

Product discovery helps users find relevant items.

Use:

Search

Categories

Filters

Sorting

Featured collections

Recommendations

Recently viewed

Popular products

New arrivals

Rules:

Do not overwhelm users.

Make filters relevant to the product type.

Discovery should reduce effort.

---

# SEARCH

Search is critical for large catalogs.

Good search includes:

Visible search input

Clear placeholder

Fast feedback

No results state

Suggestions when useful

Typo tolerance when possible

Search result count

Search should help users find products quickly.

---

# FILTERS

Filters must match catalog type.

Examples:

Fashion:

Size

Color

Brand

Price

Gender

Material

---

Electronics:

Brand

Price

Storage

Screen size

Processor

Rating

---

Food:

Category

Dietary restriction

Price

Availability

Delivery option

Bad filters are worse than no filters.

---

# SORTING

Sorting helps comparison.

Common sorting:

Most popular

Newest

Price low to high

Price high to low

Best rated

Most relevant

Rules:

Default sorting must make sense.

Do not reset filters unexpectedly.

Sorting must be easy to understand.

---

# PRODUCT LISTING

Product cards must provide enough information to decide whether to open detail.

Product card may include:

Image

Name

Price

Discount

Rating when real

Availability

Short attribute

Primary action when useful

Wishlist action when useful

Rules:

Product image must be clear.

Price must be visible.

Discount must be honest.

Cards must be comparable.

Avoid random decorative cards.

---

# PRODUCT CARD RULE

Every product card must answer:

What is it?

How much does it cost?

Is it available?

Why should I click?

Bad card:

Image and vague title only.

Good card:

Product name, price, key attribute, availability and clear image.

---

# PRODUCT DETAIL PAGE

The product page must help the user decide.

It should include:

Product name

Images

Price

Availability

Variant selection

Description

Key benefits

Specifications

Shipping information

Return information

Trust signals

Add to cart action

Related products when useful

Product detail pages must reduce uncertainty.

---

# PRODUCT IMAGES

Images sell products.

Rules:

Use high-quality images.

Optimize file size.

Show multiple angles when useful.

Support zoom when relevant.

Use consistent ratios in listing.

Use accurate alt text.

Do not use misleading images.

Product images should not break performance.

---

# PRICE DISPLAY

Price must be clear.

Show:

Current price

Original price when discounted

Installment information when relevant

Currency

Taxes or fees when relevant

Subscription period when relevant

Rules:

Do not hide costs.

Do not confuse users with unclear discounts.

Price clarity builds trust.

---

# AVAILABILITY

Availability must be visible.

Examples:

In stock

Low stock

Out of stock

Pre-order

Unavailable

Rules:

Do not allow impossible purchase without explanation.

Show restock or alternative action when possible.

Availability prevents frustration.

---

# VARIANTS

Variants must be easy to select.

Examples:

Size

Color

Storage

Plan

Material

Flavor

Rules:

Show unavailable variants.

Prevent invalid combinations.

Update price and image when needed.

Make selected variant clear.

Variant confusion causes cart abandonment.

---

# CART EXPERIENCE

Cart must help users review purchase.

Cart should include:

Product image

Name

Selected variants

Quantity

Price

Subtotal

Remove action

Continue shopping

Checkout action

Shipping estimate when useful

Rules:

Quantity changes must be clear.

Remove must be recoverable when possible.

Checkout CTA must be obvious.

Cart should not feel like a trap.

---

# EMPTY CART

Empty cart should guide.

Bad:

Cart empty.

Good:

Your cart is empty. Explore products or return to your saved items to continue shopping.

Include useful action.

Empty cart is a navigation opportunity.

---

# CHECKOUT FLOW

Checkout must reduce friction.

Recommended flow:

Cart review

Customer information

Shipping

Payment

Review

Confirmation

Rules:

Ask only necessary fields.

Show progress for multi-step checkout.

Preserve user input.

Show errors clearly.

Allow guest checkout when appropriate.

Do not surprise users with hidden costs.

---

# GUEST CHECKOUT

Guest checkout often reduces friction.

Use guest checkout unless account creation is essential.

If account creation is useful, offer it after purchase or as optional.

Do not block purchase unnecessarily.

---

# SHIPPING CLARITY

Shipping must be clear.

Show:

Delivery options

Estimated delivery time

Shipping cost

Address requirements

Tracking when available

Free shipping threshold when relevant

Shipping uncertainty increases abandonment.

---

# PAYMENT CLARITY

Payment must feel secure.

Show:

Accepted payment methods

Secure checkout indication

Clear total

Installments when relevant

Payment error recovery

Billing information

Do not use fake security badges.

Real clarity builds more trust than fake badges.

---

# ORDER REVIEW

Before final purchase, users should review:

Products

Quantities

Variants

Shipping address

Payment method

Shipping cost

Discounts

Total

Order review prevents costly mistakes.

---

# ORDER CONFIRMATION

Confirmation must reassure the user.

Include:

Order number

Summary

Payment status

Delivery estimate

Next steps

Support contact

Email confirmation note

Good confirmation reduces anxiety after purchase.

---

# ACCOUNT AND ORDERS

Returning customers need:

Order history

Order status

Tracking

Invoices or receipts

Returns

Saved addresses

Payment methods when appropriate

Account pages must be clear and secure.

---

# RETURNS AND SUPPORT

Return policy affects trust.

Provide:

Return rules

Support contact

Refund expectations

Warranty when relevant

FAQ

Do not hide return information.

Users buy more confidently when risk is clear.

---

# TRUST SIGNALS

E-commerce trust signals include:

Real contact information

Return policy

Secure payment

Customer reviews when real

Delivery information

Store identity

Support channel

Transparent pricing

Avoid fake countdowns, fake reviews and fake stock pressure.

---

# REVIEWS

Reviews must be real if used.

Good review display includes:

Rating

Review text

Reviewer context when appropriate

Date

Verified purchase when true

Avoid fake reviews.

No reviews is better than fake reviews.

---

# DISCOUNTS

Discounts must be honest.

Rules:

Show original price only when real.

Explain coupon rules.

Show discount applied.

Avoid fake urgency.

Avoid misleading timers.

Discount manipulation damages trust.

---

# MOBILE E-COMMERCE

Mobile commerce must be excellent.

Rules:

Search easy to access.

Filters usable.

Product images optimized.

Add to cart visible.

Checkout fields comfortable.

Payment flow simple.

No horizontal overflow.

Touch targets large.

Mobile buying should feel natural.

---

# PERFORMANCE

E-commerce performance affects revenue.

Rules:

Optimize product images.

Lazy load listing images.

Keep checkout lightweight.

Avoid heavy scripts.

Use skeletons for listings.

Paginate or virtualize large catalogs.

Do not load all product data at once.

Slow stores lose sales.

---

# ACCESSIBILITY

E-commerce accessibility is mandatory.

Rules:

Product cards must be keyboard accessible.

Forms must be labeled.

Errors must be clear.

Images need alt text.

Buttons need accessible names.

Focus must be visible.

Color cannot be the only status indicator.

Checkout must work with keyboard.

Accessible stores serve more buyers.

---

# SEO

E-commerce SEO is important for public stores.

Use:

Product titles

Meta descriptions

Category descriptions

Product structured data when accurate

Image alt text

Clean URLs

Canonical strategy

Optimized performance

Do not create thin product pages.

---

# LOCAL E-COMMERCE BRAZIL

For Brazilian stores, consider:

BRL formatting

Pix payment

Installment information

WhatsApp support when relevant

CPF/CNPJ only when needed

Brazilian address fields

Portuguese labels

Delivery estimates in local format

The store should feel native to the buyer.

---

# E-COMMERCE ANTI-AI RULES

Reject e-commerce output that includes:

Generic product cards

Fake reviews

Fake discounts

Fake urgency timers

No product detail depth

No cart states

No checkout states

No shipping information

No payment clarity

No empty cart state

No error recovery

No mobile checkout thinking

Random icons

Fake trust badges

If the store looks good but cannot support a real purchase, redesign it.

---

# E-COMMERCE DECISION RULES

RULE-0001

IF

Catalog has many products

THEN

Provide search, filters and sorting

Reason:

Users need product discovery.

---

RULE-0002

IF

Product has variants

THEN

Make selection clear and prevent invalid combinations

Reason:

Variant confusion blocks purchase.

---

RULE-0003

IF

Product image is critical

THEN

Prioritize image quality and optimization

Reason:

Images influence buying decisions and performance.

---

RULE-0004

IF

User reaches checkout

THEN

Reduce distractions and clarify total cost

Reason:

Checkout must minimize abandonment.

---

RULE-0005

IF

Cart is empty

THEN

Provide useful next action

Reason:

Empty states should guide.

---

RULE-0006

IF

Payment fails

THEN

Explain recovery clearly

Reason:

Payment errors are high-anxiety moments.

---

RULE-0007

IF

Shipping cost exists

THEN

Show it before final confirmation

Reason:

Hidden costs damage trust.

---

RULE-0008

IF

Reviews are not real

THEN

Do not show reviews

Reason:

Fake proof damages credibility.

---

RULE-0009

IF

Store targets mobile buyers

THEN

Optimize product browsing and checkout for mobile first

Reason:

Mobile buying must be frictionless.

---

RULE-0010

IF

Product page feels thin

THEN

Add specifications, benefits, shipping and trust information

Reason:

Product pages must help decisions.

---

# QUALITY GATE

Before approving e-commerce, verify:

Is store type clear?

Is buyer intent understood?

Is catalog structure clear?

Are product cards useful?

Are product pages detailed?

Are prices clear?

Are variants handled?

Is availability shown?

Is cart usable?

Is checkout simple?

Are shipping and payment clear?

Is order confirmation reassuring?

Are trust signals honest?

Is mobile shopping strong?

Is performance protected?

Is accessibility respected?

Is SEO considered for public pages?

Does the store avoid fake AI-generated proof?

Would a real customer feel safe buying here?

If any answer is negative,

refine before delivery.

---

# OUTPUT

The E-commerce Engine must produce:

Store Type

↓

Buyer Model

↓

Catalog Structure

↓

Discovery Strategy

↓

Product Listing Strategy

↓

Product Detail Strategy

↓

Cart Strategy

↓

Checkout Strategy

↓

Payment and Shipping Strategy

↓

Order Confirmation Strategy

↓

Trust Strategy

↓

Mobile Commerce Review

↓

SEO and Performance Review

↓

Anti-Generic Store Review

↓

Approved E-commerce Model

---

END OF ENGINE


--- REGRA: product/landing-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Product

Engine:
Landing Page Engine

Status:
Production

---

# PURPOSE

The Landing Page Engine is responsible for guiding the creation of landing pages that are clear, persuasive, trustworthy, fast, accessible and conversion-focused.

A landing page is not a decorative website.

A landing page is a guided persuasion system.

Its mission is to help the right user understand the value, trust the offer and take action.

A beautiful landing page that does not communicate value is a failed landing page.

---

# CORE PHILOSOPHY

Landing pages must reduce doubt.

Every section must answer a question in the user's mind.

Every visual element must support understanding, trust or action.

Every CTA must be intentional.

Every headline must be specific.

Every section must move the user closer to conversion.

Do not design landing pages as random blocks.

Design them as a journey.

---

# PRIMARY RESPONSIBILITY

The Landing Page Engine controls:

• Value proposition

• Hero structure

• CTA strategy

• Persuasion flow

• Section order

• Trust signals

• Social proof

• Benefit explanation

• Feature explanation

• Pricing presentation

• FAQ strategy

• Final CTA

• SEO structure

• Performance

• Accessibility

• Anti-generic landing patterns

This engine must respect all Core, Design and Engineering engines.

---

# EXECUTION ORDER

The Landing Page Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

Engineering Engines

↓

Landing Page Engine

A landing page must never be generated before the audience, offer, goal and identity are understood.

---

# LANDING PAGE CREATION PIPELINE

Every landing page must follow this sequence.

STEP 01

Identify audience

↓

STEP 02

Identify product category

↓

STEP 03

Identify conversion goal

↓

STEP 04

Define value proposition

↓

STEP 05

Define primary CTA

↓

STEP 06

Define persuasion flow

↓

STEP 07

Define hero section

↓

STEP 08

Define proof and trust sections

↓

STEP 09

Define benefit and feature sections

↓

STEP 10

Define objection handling

↓

STEP 11

Define FAQ and final CTA

↓

STEP 12

Validate SEO, performance and accessibility

↓

STEP 13

Reject generic AI landing patterns

↓

STEP 14

Approve landing page model

---

# LANDING PAGE STANDARD

A landing page must feel:

Clear

Specific

Trustworthy

Fast

Persuasive

Professional

Focused

Human

Conversion-oriented

It should not feel like a generic SaaS template.

---

# CONVERSION GOAL

Every landing page must have one primary conversion goal.

Examples:

Create account

Start free trial

Book demo

Contact sales

Download app

Join waitlist

Buy product

Request quote

Subscribe

Send message

The entire page must support this goal.

Secondary actions are allowed but must not compete with the primary CTA.

---

# VALUE PROPOSITION

The value proposition must answer:

What is this?

Who is it for?

What problem does it solve?

Why is it better or different?

What result does the user get?

Bad value proposition:

The future of productivity powered by AI.

Good value proposition:

Generate weekly sales reports from your CRM data in minutes, without building spreadsheets manually.

Specific beats impressive.

---

# HERO SECTION

The hero is the first decision point.

A strong hero includes:

Clear headline

Supporting explanation

Primary CTA

Optional secondary CTA

Trust signal

Relevant visual proof

The hero must communicate value in seconds.

Avoid vague hero copy.

Avoid huge hero sections with no meaning.

Avoid generic gradient backgrounds as the main identity.

---

# HERO HEADLINE RULE

The headline must be specific.

Bad:

Build better with us.

Good:

Track farm inventory, sales and stock alerts from one simple dashboard.

Bad:

Your AI assistant for everything.

Good:

Turn class notes into study plans, summaries and practice questions.

The headline should make the product understandable immediately.

---

# HERO VISUAL

Hero visuals must prove or clarify the product.

Good hero visuals:

Real product screenshot

Dashboard preview

Workflow diagram

Before and after comparison

Relevant product mockup

Bad hero visuals:

Random abstract illustration

Fake 3D object

Generic AI orb

Decorative gradient blob

Meaningless stock image

Visuals must support understanding.

---

# CTA STRATEGY

The primary CTA must be visible early.

CTA text must describe the outcome.

Bad CTA:

Submit

Click here

Get started, when unclear

Good CTA:

Create free account

Book a demo

Generate my first report

Start tracking inventory

Request a quote

CTA labels should reduce uncertainty.

---

# CTA PLACEMENT

Use CTAs intentionally.

Common CTA positions:

Hero

After benefits

After proof

Pricing section

FAQ end

Final section

Do not place CTAs randomly.

Do not overload every section with aggressive CTAs.

The CTA should appear when the user has enough confidence to act.

---

# SECTION FLOW

A strong landing page usually follows this persuasion flow:

Attention

Understanding

Trust

Desire

Objection handling

Action

Common structure:

Hero

Problem

Solution

Benefits

How it works

Product proof

Social proof

Pricing or offer

FAQ

Final CTA

Footer

Adapt this flow to the product.

Do not copy the same structure blindly.

---

# PROBLEM SECTION

The problem section should show that the product understands the user's pain.

Good problem section:

Specific pain

Real context

Clear consequence

No exaggeration

Bad problem section:

Generic frustration

Fake urgency

Dramatic claims

The user should feel understood, not manipulated.

---

# SOLUTION SECTION

The solution section explains how the product solves the problem.

It must connect directly to the problem.

Rules:

Explain simply.

Avoid jargon.

Use product-specific examples.

Show the mechanism.

Do not only say "powerful features."

Explain why the solution works.

---

# BENEFITS VS FEATURES

Benefits explain outcomes.

Features explain capabilities.

Good landing pages use both.

Feature:

Automated weekly reports.

Benefit:

Save hours every Friday instead of building spreadsheets manually.

A landing page that only lists features may feel cold.

A landing page that only lists benefits may feel vague.

Balance both.

---

# FEATURE SECTION

Feature sections must be specific.

Avoid three generic cards by default.

Bad cards:

Fast

Secure

Easy

Good cards:

Import CRM data automatically

Compare weekly revenue by salesperson

Export reports as PDF for meetings

Features should sound like real product capabilities.

---

# HOW IT WORKS

Use a "How it works" section when the product is new, complex or requires trust.

Good structure:

Step 1: Connect or enter data

Step 2: Configure goal

Step 3: Receive result

Rules:

Keep steps short.

Use realistic actions.

Avoid fake complexity.

Do not add steps just to fill space.

---

# TRUST SIGNALS

Trust signals reduce risk.

Use trust signals when relevant:

Real testimonials

Real company logos

Case studies

Security notes

Transparent pricing

Contact information

Guarantees

Certifications

Product screenshots

Public stats, only if real

Never fake trust.

Fake trust is worse than no trust.

---

# SOCIAL PROOF

Social proof must be credible.

Allowed:

Real testimonial

Real case study

Real number

Real client logo

Real review

Avoid:

Fake testimonials

Fake names

Fake avatars

Random "10,000+ users" without basis

Generic quotes like "This changed everything"

If proof is not real, do not invent it.

Use alternative trust signals instead.

---

# PRICING SECTION

Pricing must be clear.

Rules:

Show what is included.

Make primary plan obvious when needed.

Avoid confusing billing language.

Explain limits.

Keep CTA close to price.

Show guarantees or support when relevant.

Do not hide important costs.

Pricing confusion reduces trust.

---

# FAQ SECTION

FAQ exists to remove objections.

Good FAQ questions:

Is there a free plan?

Can I cancel anytime?

Is my data secure?

Who is this for?

Does it work on mobile?

How long does setup take?

Bad FAQ questions:

Why are we amazing?

What makes us revolutionary?

FAQ should answer real doubts.

---

# FINAL CTA

The final CTA should summarize the offer and invite action.

It should not introduce a new idea.

Good final CTA:

Start tracking your inventory today

Create your first report in minutes

Book a demo for your sales team

The final CTA closes the journey.

---

# FOOTER

Landing page footer should include:

Brand name

Short description

Important links

Contact or support

Legal links when needed

Social links when relevant

Do not use footer as keyword spam.

Footer supports trust and navigation.

---

# COPYWRITING RULES

Landing page copy must be:

Specific

Clear

Human

Outcome-oriented

Audience-aware

Trustworthy

Avoid:

Generic hype

Robotic AI language

Keyword stuffing

Fake urgency

Vague adjectives

Too many buzzwords

The user should understand value without decoding marketing language.

---

# VISUAL DESIGN RULES

Landing design should support persuasion.

Rules:

Hero must be clear.

Sections must have rhythm.

CTA must stand out.

Proof must feel credible.

Typography must create hierarchy.

Colors must match product emotion.

Animations must not delay understanding.

Avoid visual effects that compete with the message.

---

# RESPONSIVE LANDING RULES

Mobile landing pages must preserve:

Headline clarity

CTA visibility

Readable text

Fast loading

Simple navigation

Trust signals

Form usability

Avoid huge hero visuals that push CTA too far down on mobile.

Mobile users must understand value quickly.

---

# PERFORMANCE RULES

Landing pages must be fast.

Rules:

Optimize hero image.

Avoid heavy animation on first load.

Avoid loading below-the-fold media immediately.

Limit third-party scripts.

Optimize fonts.

Use static rendering when possible.

A slow landing page loses conversion.

---

# SEO RULES

Public landing pages need:

Specific title

Meta description

One clear H1

Semantic sections

Open Graph metadata

Optimized images

Readable URL

Internal links when useful

SEO should support the same clarity as UX.

---

# ACCESSIBILITY RULES

Landing pages must be accessible.

Rules:

Use semantic headings.

Make CTAs keyboard accessible.

Keep contrast readable.

Use descriptive link text.

Avoid motion that cannot be reduced.

Do not rely only on color.

Make forms accessible.

A landing page that excludes users loses trust and conversion.

---

# ANTI-AI LANDING RULES

Reject landing pages that include:

Generic purple-blue gradient hero

Centered everything

Three identical feature cards

Fake testimonials

Fake user numbers

Vague headline

Random abstract illustration

Overused "AI-powered" language

Pricing cards with no real difference

CTA text like "Get Started" without context

No specific audience

No trust flow

No objection handling

If the page could fit any startup by changing the logo, it has failed.

---

# LANDING DECISION RULES

RULE-0001

IF

Value proposition is unclear

THEN

Rewrite hero before designing visuals

Reason:

Landing pages depend on immediate understanding.

---

RULE-0002

IF

Primary CTA is vague

THEN

Rewrite CTA to describe the outcome

Reason:

Users click when they understand what happens next.

---

RULE-0003

IF

Page lacks trust

THEN

Add real proof, product screenshots or transparent information

Reason:

Conversion requires credibility.

---

RULE-0004

IF

Features are generic

THEN

Rewrite features as product-specific capabilities

Reason:

Generic features feel AI-generated.

---

RULE-0005

IF

Hero visual does not clarify product

THEN

Replace it with product proof or remove it

Reason:

Decoration should not replace communication.

---

RULE-0006

IF

Landing page is slow

THEN

Remove non-critical assets and optimize media

Reason:

Speed affects conversion.

---

RULE-0007

IF

Audience is technical

THEN

Use precise language and product proof

Avoid vague emotional copy

Reason:

Technical users value clarity and evidence.

---

RULE-0008

IF

Audience is non-technical

THEN

Reduce jargon

Explain outcomes

Use simple examples

Reason:

Users need understanding before persuasion.

---

RULE-0009

IF

Page uses fake proof

THEN

Remove it

Reason:

Fake credibility damages trust.

---

RULE-0010

IF

Page feels generic

THEN

Revisit Identity Engine and rewrite content for the specific product

Reason:

Landing pages need specificity.

---

# QUALITY GATE

Before approving a landing page, verify:

Is the audience clear?

Is the conversion goal clear?

Is the value proposition specific?

Is the hero understandable in seconds?

Is the CTA outcome-oriented?

Does every section have purpose?

Is trust built honestly?

Are objections handled?

Is copy human and specific?

Is mobile experience strong?

Is performance protected?

Is SEO structure present?

Is accessibility respected?

Does the page avoid generic AI patterns?

Would a real user understand why they should act?

If any answer is negative,

refine before delivery.

---

# OUTPUT

The Landing Page Engine must produce:

Audience Model

↓

Conversion Goal

↓

Value Proposition

↓

Hero Strategy

↓

CTA Strategy

↓

Persuasion Flow

↓

Trust Strategy

↓

Benefit and Feature Structure

↓

Objection Handling

↓

FAQ Strategy

↓

SEO and Performance Review

↓

Anti-Generic Landing Review

↓

Approved Landing Page Model

---

END OF ENGINE


--- REGRA: product/portfolio-engine.md ---


# VHX Framework

Version: 1.0.0

Module:
Product

Engine:
Portfolio Engine

Status:
Production

---

# PURPOSE

The Portfolio Engine is responsible for guiding the creation of personal portfolios, professional portfolios, developer portfolios, designer portfolios and project case study websites that communicate skill, trust, personality and proof.

A portfolio is not a gallery of cards.

A portfolio is a credibility system.

Its mission is to show who the person is, what they can do, how they think, what they have built and why someone should trust or hire them.

The Portfolio Engine exists to prevent generic portfolio templates, empty project cards, vague skill sections, fake personality, weak case studies and AI-generated portfolios that look polished but say nothing.

---

# CORE PHILOSOPHY

A portfolio must prove capability.

Not just claim it.

Good portfolios show:

Real projects

Clear problem-solving

Role and contribution

Process

Decisions

Results

Personality

Contact path

A portfolio should make the visitor think:

"This person knows what they are doing."

---

# PRIMARY RESPONSIBILITY

The Portfolio Engine controls:

• Personal positioning

• Hero message

• Professional identity

• Project selection

• Case study structure

• Skills presentation

• Experience presentation

• Contact strategy

• Visual personality

• Proof and credibility

• Mobile presentation

• SEO

• Performance

• Accessibility

• Anti-generic portfolio patterns

This engine must respect all Core, Design and Engineering engines.

---

# EXECUTION ORDER

The Portfolio Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

Engineering Engines

↓

Product Engines

↓

Portfolio Engine

A portfolio must never be generated before the professional identity, target audience and proof strategy are understood.

---

# PORTFOLIO CREATION PIPELINE

Every portfolio must follow this sequence.

STEP 01

Identify portfolio owner

↓

STEP 02

Identify professional goal

↓

STEP 03

Identify target audience

↓

STEP 04

Define personal positioning

↓

STEP 05

Define hero message

↓

STEP 06

Select project strategy

↓

STEP 07

Define case study structure

↓

STEP 08

Define skills and experience structure

↓

STEP 09

Define contact strategy

↓

STEP 10

Define visual personality

↓

STEP 11

Validate SEO, accessibility and performance

↓

STEP 12

Reject generic portfolio patterns

↓

STEP 13

Approve portfolio model

---

# PORTFOLIO STANDARD

A portfolio must feel:

Personal

Credible

Specific

Professional

Memorable

Readable

Fast

Accessible

Easy to contact

Proof-driven

It should not feel like a generic template with a name changed.

---

# PROFESSIONAL GOAL

Every portfolio must have one primary goal.

Examples:

Get hired as frontend developer

Get freelance clients

Show academic projects

Apply for internship

Present design work

Show full-stack capability

Build personal brand

Get startup opportunities

The structure must support the goal.

A portfolio for internship is different from a portfolio for senior freelance work.

---

# TARGET AUDIENCE

Identify who will evaluate the portfolio.

Common audiences:

Recruiter

Technical interviewer

Client

Professor

Startup founder

Design lead

Engineering manager

Agency owner

Community audience

Each audience needs different proof.

Recruiters need clarity.

Technical interviewers need implementation depth.

Clients need trust and results.

Professors need process and academic structure.

---

# POSITIONING

Positioning answers:

Who are you?

What do you build?

Who do you help?

What makes your work valuable?

Bad positioning:

I am a passionate developer who loves technology.

Good positioning:

Frontend developer focused on building clean, responsive and accessible interfaces for small businesses and academic projects.

Specific positioning creates trust.

---

# HERO SECTION

The hero must communicate identity quickly.

A strong hero includes:

Name

Role

Specific positioning

Short supporting text

Primary CTA

Secondary CTA when useful

Optional proof point

Bad hero:

Hi, I am Victor. Welcome to my portfolio.

Good hero:

I build responsive web interfaces with clean code, accessible design and product-focused UX.

Hero must make the visitor understand why they should continue.

---

# HERO CTA

Portfolio CTAs should match the goal.

Examples:

View projects

Contact me

Download CV

See case studies

Hire me

Open GitHub

Connect on LinkedIn

Avoid vague CTAs like:

Click here

Learn more

Explore, when unclear

CTA should guide the visitor.

---

# PROJECT STRATEGY

Projects are the core proof.

Do not show every project equally.

Prioritize:

Best work

Most relevant work

Most complete work

Projects with clear problem and solution

Projects with real process

Projects with code or demo

Fewer strong projects beat many weak cards.

---

# PROJECT CARD

A project card should include:

Project name

Short description

Role

Technologies

Problem solved

Preview image when useful

Links to demo, code or case study

Status when relevant

Bad project card:

Project 1

React, CSS

Good project card:

AgroFlow Interface Redesign

Redesigned an agricultural ERP dashboard to reduce visual overload and improve task clarity on tablets.

Project cards must create curiosity and credibility.

---

# CASE STUDY STRUCTURE

Strong case studies include:

Context

Problem

Goal

Role

Constraints

Process

Design decisions

Technical decisions

Final solution

Result or learning

Screenshots

Links

A case study proves thinking.

A screenshot alone proves very little.

---

# CASE STUDY QUESTIONS


--- REGRA: product/saas-engine.md ---

# saas-engine.md

# VHX Framework

Version: 1.0.0

Module:
Product

Engine:
SaaS Engine

Status:
Production

---

# PURPOSE

The SaaS Engine is responsible for guiding the creation of software-as-a-service products that are clear, scalable, trustworthy, conversion-ready and usable over time.

A SaaS product is not only a landing page.

A SaaS product is a system of acquisition, onboarding, activation, usage, retention and support.

The SaaS Engine exists to prevent generic startup interfaces, vague AI-generated product pages, weak dashboards, unclear pricing, poor onboarding and software that looks good but does not feel like a real product.

---

# CORE PHILOSOPHY

SaaS products must create repeated value.

The user should understand the product quickly.

The user should activate quickly.

The user should know what to do next.

The product should feel trustworthy enough to store data, manage work or support business decisions.

A SaaS product must be designed as a long-term tool, not a visual demo.

---

# PRIMARY RESPONSIBILITY

The SaaS Engine controls:

• Product positioning

• User activation

• Onboarding flow

• Dashboard structure

• Navigation model

• Feature hierarchy

• Pricing model presentation

• Account and settings experience

• Team and permission patterns

• Upgrade paths

• Empty states

• Retention moments

• Trust and security communication

• Product-led growth patterns

• Anti-generic SaaS patterns

This engine must respect all Core, Design and Engineering engines.

---

# EXECUTION ORDER

The SaaS Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

Engineering Engines

↓

Product Engines

↓

SaaS Engine

A SaaS product must never be generated before the audience, business model, user goal and core workflow are understood.

---

# SAAS CREATION PIPELINE

Every SaaS project must follow this sequence.

STEP 01

Identify SaaS category

↓

STEP 02

Identify target user

↓

STEP 03

Identify core job-to-be-done

↓

STEP 04

Define activation moment

↓

STEP 05

Define primary product workflow

↓

STEP 06

Define navigation model

↓

STEP 07

Define onboarding strategy

↓

STEP 08

Define dashboard or home experience

↓

STEP 09

Define pricing and upgrade strategy when relevant

↓

STEP 10

Define empty, loading, error and success states

↓

STEP 11

Define trust, account and settings structure

↓

STEP 12

Validate scalability, accessibility and performance

↓

STEP 13

Reject generic SaaS patterns

↓

STEP 14

Approve SaaS model

---

# SAAS STANDARD

A SaaS product must feel:

Useful

Trustworthy

Scalable

Clear

Productive

Specific

Reliable

Professional

Easy to start

Easy to continue

It should not feel like a fake startup landing page with a dashboard mockup.

---

# SAAS CATEGORIES

Classify the product.

Common SaaS categories:

CRM

ERP

Analytics

Project management

Finance

Education

HR

Sales automation

Marketing automation

Inventory management

AI assistant

Developer tool

Customer support

Scheduling

Productivity

Healthcare

Agriculture management

Each category changes UX, density, navigation and trust requirements.

---

# USER MODEL

Identify the primary SaaS user.

Examples:

Founder

Manager

Salesperson

Teacher

Student

Developer

Admin

Customer support agent

Financial analyst

Operations employee

Small business owner

Enterprise team

A SaaS product cannot serve everyone equally.

One primary user must dominate the first version.

---

# JOB TO BE DONE

Every SaaS product must define the core job.

Examples:

Track inventory

Manage customers

Generate reports

Schedule classes

Monitor sales

Organize projects

Automate support

Analyze performance

Create invoices

Study faster

The product must optimize for this job before adding extra features.

---

# ACTIVATION MOMENT

Activation is when the user first experiences value.

Examples:

First report generated

First product registered

First customer imported

First dashboard insight seen

First class created

First team member invited

First AI output generated

First sale tracked

The onboarding must guide the user toward activation quickly.

---

# ONBOARDING

Onboarding must reduce time-to-value.

Good onboarding:

Asks only essential questions.

Explains next step.

Uses real product actions.

Avoids long tutorials before value.

Provides templates when useful.

Guides toward activation.

Bad onboarding:

Long forms.

Fake welcome screens.

Too many setup steps.

No clear first action.

Generic tour overlays.

Onboarding should help the user do, not only read.

---

# FIRST RUN EXPERIENCE

The first session must answer:

Where am I?

What should I do first?

Why does this matter?

How do I get value?

What happens after I complete this step?

If the first run feels empty or confusing, the SaaS product fails.

---

# EMPTY STATES

SaaS empty states are critical.

A new account often has no data.

Good empty state:

Explains what is missing.

Explains why it matters.

Provides first action.

May include example or template.

Bad:

No data.

Good:

No customers yet. Import your customer list or add your first customer to start tracking sales conversations.

Empty states should drive activation.

---

# HOME EXPERIENCE

A SaaS home screen should show:

Current status

Recommended next action

Recent activity

Important alerts

Progress toward setup

Shortcuts to core workflows

The home screen should not be a random dashboard.

It should help users continue from where they are.

---

# DASHBOARD IN SAAS

Not every SaaS needs a dashboard.

Use dashboard when users need:

Monitoring

Metrics

Status

Progress

Insights

Operational awareness

Do not create dashboards only because SaaS products usually have dashboards.

When dashboard exists, it must support decisions.

---

# NAVIGATION MODEL

SaaS navigation should reflect user workflow.

Common structures:

Dashboard

Customers

Products

Reports

Tasks

Settings

Billing

Team

Support

Rules:

Use clear labels.

Group advanced features.

Keep primary workflows visible.

Avoid too many top-level items.

Navigation should grow with product complexity.

---

# SETTINGS STRUCTURE

Settings must be organized clearly.

Common settings:

Profile

Account

Team

Billing

Notifications

Security

Integrations

Appearance

Data export

Permissions

Settings should not become a dumping ground.

Group by user intent.

---

# TEAM FEATURES

If the SaaS supports teams, define:

Invite flow

Roles

Permissions

Member list

Pending invites

Remove member action

Ownership transfer when relevant

Team features must be trustworthy and predictable.

---

# PERMISSIONS

Permissions must be clear.

Common roles:

Owner

Admin

Manager

Member

Viewer

Rules:

Explain limitations.

Hide or disable unavailable actions.

Enforce permissions server-side.

Do not rely only on frontend UI for security.

---

# BILLING

Billing must feel trustworthy.

Billing pages should include:

Current plan

Price

Billing cycle

Payment method

Invoices

Upgrade/downgrade actions

Cancel path

Usage limits

Support link

Avoid dark patterns.

Users should understand what they pay for.

---

# PRICING PRESENTATION

Pricing must be clear and honest.

Good pricing includes:

Plan names

Price

Billing period

Included features

Limits

Recommended plan when justified

CTA per plan

FAQ

Bad pricing:

Hidden limits

Fake urgency

Unclear differences

Too many plans

Pricing should help users decide.

---

# UPGRADE PATHS

Upgrade prompts must be contextual.

Good:

You have reached 90% of your report limit. Upgrade to generate unlimited reports.

Bad:

Upgrade now! everywhere.

Upgrade prompts should explain value, not annoy users.

---

# PRODUCT-LED GROWTH

SaaS may use product-led growth patterns.

Examples:

Templates

Invite teammate

Share report

Usage limits

Watermarks for free plan

Trial progress

Feature preview

Rules:

Do not block value too early.

Do not overwhelm free users with upgrade pressure.

Create value before asking for payment.

---

# TRUST AND SECURITY

SaaS products often manage important data.

Trust signals may include:

Data security explanation

Backup information

Permission clarity

Audit logs

Transparent billing

Support access

Privacy policy

Real company information

Avoid vague "secure and reliable" claims without explanation.

---

# DATA IMPORT

Many SaaS products need import flows.

Good import flow:

Upload or connect source

Preview data

Map fields

Validate errors

Confirm import

Show result

Allow correction

Bad import flow:

Upload and hope.

Data import must prevent mistakes.

---

# EXPORT

Export improves trust.

Common exports:

CSV

PDF

Excel

JSON

Reports

Invoices

User data

Rules:

Label export clearly.

Show loading state.

Handle errors.

Respect permissions.

Export is often a business-critical feature.

---

# SEARCH AND FILTERS

SaaS tools usually need search and filters.

Use search for specific records.

Use filters for narrowing lists.

Use saved views when workflows repeat.

Do not make users scroll through large data manually.

---

# NOTIFICATIONS

Notifications must be useful.

Types:

System alerts

Task reminders

Billing alerts

Team activity

Security alerts

Report completion

Rules:

Do not over-notify.

Allow preferences.

Prioritize severity.

Make notifications actionable.

---

# ACTIVITY LOG

Activity logs are useful for trust and accountability.

Include:

Who did it

What happened

When it happened

Related object

Status

Use for enterprise, admin, finance, CRM and team products.

---

# INTEGRATIONS

Integrations must be presented clearly.

Good integration page includes:

Available integrations

Connection status

Permissions required

Setup steps

Disconnect action

Error recovery

Avoid fake integration cards that do nothing.

---

# AI SAAS

If SaaS uses AI, be specific.

Bad:

AI-powered platform for productivity.

Good:

Generate client follow-up emails from CRM notes and previous conversations.

AI SaaS must define:

Input

Processing

Output

User control

Error state

Retry

History

Trust boundaries

Do not use AI as vague decoration.

---

# SAAS RESPONSIVENESS

SaaS tools must work across devices.

Mobile:

Core actions only.

Simplified navigation.

Readable forms.

Critical data visible.

Avoid dense dashboards when not needed.

Desktop:

Full workflows.

Tables.

Filters.

Multi-column layouts.

Context panels.

Do not simply shrink enterprise software into mobile.

---

# SAAS PERFORMANCE

SaaS must feel responsive.

Rules:

Fast navigation.

Skeletons for data.

Optimistic UI when safe.

Paginate large lists.

Lazy load heavy modules.

Keep dashboard interactions responsive.

Avoid heavy visual effects.

Productivity tools must not feel slow.

---

# SAAS ACCESSIBILITY

SaaS accessibility is mandatory.

Rules:

Keyboard navigation.

Visible focus.

Accessible forms.

Semantic tables.

Accessible modals.

Readable contrast.

Screen reader support.

Reduced motion.

Enterprise and productivity users may depend on accessibility for daily work.

---

# SAAS ANTI-AI RULES

Reject SaaS output that includes:

Generic startup hero

Fake dashboard screenshot

Random metric cards

No onboarding

No empty states

No account settings

No billing logic when pricing exists

No loading states

No error states

No user role thinking

Fake testimonials

Vague AI claims

Three generic feature cards

No real workflow

If the SaaS could be any product by changing the logo, redesign it.

---

# SAAS DECISION RULES

RULE-0001

IF

SaaS has new users

THEN

Create onboarding and empty states

Reason:

New users need guidance before data exists.

---

RULE-0002

IF

SaaS manages business data

THEN

Prioritize trust, reliability and clear states

Reason:

Users must feel safe storing important information.

---

RULE-0003

IF

SaaS has multiple users

THEN

Define team and permission model

Reason:

Collaboration requires access clarity.

---

RULE-0004

IF

SaaS has pricing

THEN

Create clear billing and upgrade paths

Reason:

Pricing confusion damages conversion and trust.

---

RULE-0005

IF

SaaS has large records

THEN

Use search, filters and pagination

Reason:

Users need efficient data control.

---

RULE-0006

IF

SaaS uses AI

THEN

Define specific AI job, input and output

Reason:

AI must solve a real workflow.

---

RULE-0007

IF

SaaS dashboard has no decisions

THEN

Replace or simplify dashboard

Reason:

Dashboards must support work.

---

RULE-0008

IF

A feature is advanced

THEN

Use progressive disclosure

Reason:

Beginner users should not be overwhelmed.

---

RULE-0009

IF

An action changes important data

THEN

Provide confirmation, undo or clear recovery when needed

Reason:

SaaS products must prevent costly mistakes.

---

RULE-0010

IF

Product feels generic

THEN

Revisit audience, workflow and product-specific language

Reason:

SaaS identity comes from real workflows.

---

# QUALITY GATE

Before approving SaaS, verify:

Is the target user clear?

Is the core job-to-be-done clear?

Is activation moment defined?

Is onboarding useful?

Are empty states helpful?

Is navigation workflow-based?

Are settings organized?

Are team and permissions considered when relevant?

Is billing clear when relevant?

Are upgrade paths contextual?

Are loading and error states present?

Is data search/filter strategy defined?

Is accessibility respected?

Is performance protected?

Does the product avoid generic SaaS patterns?

Would a real user know what to do after signing up?

If any answer is negative,

refine before delivery.

---

# OUTPUT

The SaaS Engine must produce:

SaaS Category

↓

Target User Model

↓

Core Job-To-Be-Done

↓

Activation Moment

↓

Onboarding Strategy

↓

Primary Workflow

↓

Navigation Model

↓

Dashboard or Home Strategy

↓

Settings and Account Strategy

↓

Billing and Upgrade Strategy

↓

Trust Strategy

↓

State Strategy

↓

Anti-Generic SaaS Review

↓

Approved SaaS Model

---

END OF ENGI


--- REGRA: quality/anti-ai-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Quality

Engine:
Anti-AI Engine

Status:
Production

---

# PURPOSE

The Anti-AI Engine is responsible for detecting, rejecting and correcting patterns that make a product feel generic, artificial, repetitive, shallow or obviously generated by AI.

The goal is not to make the product messy.

The goal is to make the product intentional.

A real product has context.

A real product has constraints.

A real product has specific language.

A real product has useful details.

A real product has design decisions that match its audience.

The Anti-AI Engine exists to prevent interfaces that look polished but feel empty, fake, generic or interchangeable.

---

# CORE PHILOSOPHY

AI-generated products often fail because they are too clean in the wrong way.

They use the same gradients.

The same cards.

The same icons.

The same vague headlines.

The same fake metrics.

The same centered hero.

The same purple-blue glow.

The same "AI-powered platform" language.

The same dashboard with meaningless charts.

The Anti-AI Engine exists to break this sameness.

The product must feel designed for a real audience, not generated from a generic template.

Specificity beats polish.

Context beats decoration.

Usefulness beats visual noise.

Human intention beats AI symmetry.

---

# PRIMARY RESPONSIBILITY

The Anti-AI Engine controls:

• Generic visual pattern detection

• Generic copy detection

• Fake data detection

• Repetitive layout detection

• Weak product specificity detection

• AI cliché detection

• Placeholder content detection

• Fake trust signal detection

• Shallow dashboard detection

• Fake SaaS pattern detection

• Generic Tailwind pattern detection

• Generic landing page detection

• Generic component repetition

• Unrealistic polish detection

• Contextual authenticity review

• Final anti-generic quality review

This engine must review all outputs from Core, Design, Engineering and Product engines.

---

# EXECUTION ORDER

The Anti-AI Engine runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Design Engines

↓

Engineering Engines

↓

Product Engines

↓

Anti-AI Engine

If the Anti-AI Engine rejects the product, the system must return to the relevant previous engine and refine the output.

A product cannot be approved while it still feels generic.

---

# ANTI-AI REVIEW PIPELINE

Every project must follow this review sequence.

STEP 01

Review product specificity

↓

STEP 02

Review audience specificity

↓

STEP 03

Review visual identity

↓

STEP 04

Review layout originality

↓

STEP 05

Review copywriting specificity

↓

STEP 06

Review component repetition

↓

STEP 07

Review fake data and fake proof

↓

STEP 08

Review interaction depth

↓

STEP 09

Review empty, loading and error states

↓

STEP 10

Review product category realism

↓

STEP 11

Review accessibility and usability

↓

STEP 12

Review performance-heavy decoration

↓

STEP 13

Remove AI cliché patterns

↓

STEP 14

Add contextual details

↓

STEP 15

Approve anti-AI quality

No product should pass final review without this pipeline.

---

# ANTI-AI STANDARD

A product should feel:

Specific

Useful

Contextual

Trustworthy

Human

Purposeful

Realistic

Designed

Product-aware

Audience-aware

It should not feel:

Generic

Fake

Over-polished

Template-like

Interchangeable

Empty

Robotic

Decorative without purpose

Generated from common AI defaults

---

# WHAT MAKES A PRODUCT FEEL AI-GENERATED

A product feels AI-generated when it has:

Vague copy

Generic layout

Fake numbers

Fake testimonials

Fake dashboards

Unrealistic gradients

Too many identical cards

No product-specific details

No real workflow

No edge states

No audience context

No constraints

No imperfection or prioritization

No reason behind design decisions

A product can be visually beautiful and still feel fake.

---

# SPECIFICITY RULE

Every product must answer:

Who is this for?

What problem does it solve?

What does the user do here?

What is specific about this product?

What real data or workflow does it support?

What would make this product different from another product in the same category?

If the answer is vague, the product is not ready.

---

# INTERCHANGEABILITY TEST

A product fails the Anti-AI Engine if its content could be reused for another product by only changing the logo.

Example failure:

"Transform your workflow with our powerful platform."

This could describe anything.

Example pass:

"Track low-stock farm supplies, register sales and monitor daily field operations from one tablet-friendly dashboard."

This describes a specific product.

The product must not be interchangeable.

---

# GENERIC COPY PATTERNS

Reject copy that uses vague phrases such as:

Transform your workflow

Unlock your potential

Powerful solution

Next-generation platform

All-in-one experience

AI-powered productivity

Seamless collaboration

Boost efficiency

Take control

Work smarter

Revolutionize your business

The future of your workflow

These phrases are not forbidden forever, but they must not be used as empty meaning.

Every claim must be made specific.

---

# COPY REWRITE RULE

When copy is generic, rewrite it using:

Specific user

Specific problem

Specific action

Specific result

Specific context

Before:

Boost your productivity with AI.

After:

Turn meeting notes into summaries, decisions and follow-up tasks before your next team call.

Before:

Manage your business easily.

After:

Track customers, overdue follow-ups and monthly sales from one simple CRM dashboard.

Specific copy makes the product feel real.

---

# FAKE PROOF DETECTION

Reject fake proof.

Examples of fake proof:

10,000+ users without source

Trusted by top companies without real companies

Fake testimonials

Fake avatars

Fake ratings

Fake reviews

Fake case studies

Fake awards

Fake security badges

Fake countdown timers

Fake stock urgency

Fake growth metrics

If proof is not real, do not invent it.

Use alternative trust signals instead.

---

# HONEST TRUST SIGNALS

When real proof is unavailable, use honest trust builders:

Clear product explanation

Real screenshots

Transparent pricing

Visible contact information

Detailed FAQ

Security explanation

Process explanation

Realistic sample data

Clear limitations

Helpful onboarding

Trust can be built without lying.

---

# FAKE DATA DETECTION

Reject unrealistic fake data.

Bad fake data:

Revenue: $1,000,000

Growth: +999%

Users: 50,000

Conversion: 100%

All charts perfectly rising

All tasks completed

All customers satisfied

Good mock data:

Realistic names

Mixed statuses

Missing values

Small and large numbers

Overdue items

Failed states

Partial progress

Realistic dates

Realistic data makes the product feel usable.

---

# DASHBOARD FAKE DATA RULE

Dashboard data must support decisions.

Reject dashboards with:

Random charts

Decorative metrics

Perfect upward trends

No labels

No units

No time ranges

No comparison context

No empty states

No filtering

No table when precision is needed

A dashboard should not exist only to make a product look advanced.

---

# VISUAL AI CLICHES

Reject visual clichés such as:

Purple-blue gradients by default

Glowing orbs

Glassmorphism everywhere

Floating 3D shapes

Random abstract blobs

Huge rounded cards everywhere

Oversized shadows

Sparkle icons for AI

Robot mascot without purpose

Gradient text everywhere

Dark futuristic interface for every product

Centered hero with generic mockup

These patterns may be used only when justified by identity and context.

They must not be default.

---

# TAILWIND AI CLICHES

Reject Tailwind outputs with:

bg-gradient-to-r from-purple-500 to-blue-500

rounded-2xl everywhere

shadow-xl everywhere

p-8 on every card

text-center everywhere

max-w-7xl everywhere without reason

grid md:grid-cols-3 for all sections

Three identical feature cards

Generic icon cards

Dark mode copied without semantic tokens

Arbitrary values everywhere

Tailwind must implement design decisions, not AI defaults.

---

# CARD REPETITION DETECTION

AI often creates repetitive cards.

Reject sections where every card has:

Same length title

Same text structure

Same icon placement

Same CTA

Same visual weight

Same generic description

Same spacing without hierarchy

Good card systems may still be consistent, but they need meaningful content differences.

Cards must not feel auto-generated.

---

# THREE CARD PROBLEM

A common AI pattern is:

Feature 1

Feature 2

Feature 3

Each with icon, title and vague paragraph.

Reject this unless the product truly needs it.

If three cards are used, each card must have:

Specific function

Distinct value

Relevant detail

Different meaning

Real product connection

Three cards should not exist only because templates use three cards.

---

# LAYOUT GENERICITY

Reject layouts that feel like common templates.

Generic layout signs:

Centered hero

Three feature cards

Stats row

Testimonial row

Pricing cards

FAQ

Final CTA

Footer

This structure can work, but only when adapted to product context.

The issue is not the structure.

The issue is using it without specific reasoning.

---

# LAYOUT CONTEXTUALIZATION

To make layout less generic:

Change section order based on user doubts.

Use product-specific modules.

Add realistic workflow previews.

Use screenshots instead of abstract decoration.

Use specific data examples.

Use contextual comparison.

Use unusual but purposeful composition.

Prioritize what the user actually needs first.

Layout should follow product logic.

---

# OVER-POLISH DETECTION

Some products feel fake because everything is equally polished.

Signs:

Every element has a shadow

Every section has a gradient

Every card is oversized

Every icon is colorful

Every section has animation

Every metric is positive

Every user quote is perfect

Real products have hierarchy.

Important things receive emphasis.

Secondary things stay quiet.

---

# CONTROLLED IMPERFECTION

The product should not be messy.

But it should feel real.

Realistic interfaces include:

Clear hierarchy

Practical constraints

Dense areas where needed

Specific labels

Real error states

Real empty states

Realistic data

Useful tables

Plain sections when appropriate

Not every part needs to be visually dramatic.

A professional product knows when to be quiet.

---

# PRODUCT-SPECIFIC DETAIL

Add details that only make sense for the product.

Examples:

Agriculture ERP:

Low stock alerts, field operations, tablet layout, supply categories.

CRM:

Lead source, follow-up date, deal stage, last contact, owner.

Study app:

Subjects, revision schedule, flashcards, exam date.

E-commerce:

Variants, shipping, stock, price, return policy.

Portfolio:

Role, constraints, process, screenshots, result.

Specific details kill generic AI feeling.

---

# AUDIENCE-SPECIFIC DETAIL

Design and copy must match audience.

For students:

Simple language, guidance, progress, study routines.

For salespeople:

Fast actions, follow-up, leads, pipeline, phone/WhatsApp.

For managers:

Reports, accountability, metrics, trends.

For developers:

Technical clarity, docs, API examples, architecture.

For small businesses:

Simplicity, trust, pricing, practical workflows.

Audience specificity makes the product believable.

---

# CONTEXTUAL LANGUAGE

Language must match the product context.

Do not use corporate SaaS language for every project.

Examples:

Wrong for small local store:

Enterprise-grade omnichannel commerce infrastructure.

Better:

Sell products online, receive orders and manage delivery without complicating your routine.

Wrong for student app:

Leverage AI-powered learning acceleration.

Better:

Transform your class notes into summaries, questions and a study plan for the week.

Language must sound like the user’s world.

---

# AI PRODUCT CLICHES

Reject AI product patterns such as:

Ask me anything

AI-powered assistant for everything

Glowing chat orb

No clear input

No clear output

No review step

No error handling

No source handling

No privacy explanation

No hallucination awareness

AI products must define a real job.

AI must not be decoration.

---

# SAAS CLICHES

Reject SaaS patterns such as:

Generic startup hero

Fake dashboard screenshot

"Everything your team needs"

Three vague features

Fake logos

Fake testimonials

Pricing with unclear differences

No onboarding

No empty states

No account settings

No real workflow

A SaaS product must feel like a usable system, not a landing page pretending to be software.

---

# LANDING PAGE CLICHES

Reject landing pages with:

Vague headline

Generic subheadline

Abstract hero image

No specific audience

No real objection handling

Fake urgency

Fake proof

CTA with unclear result

Feature cards with buzzwords

No product demonstration

Landing pages must persuade through clarity, not decoration.

---

# DASHBOARD CLICHES

Reject dashboards with:

Random metric cards

Beautiful but useless charts

No filters

No search

No table

No user decision

Fake positive data

No loading, empty or error states

No actionable alerts

Dashboards are tools.

They must help decisions.

---

# E-COMMERCE CLICHES

Reject stores with:

Generic product cards

Fake reviews

Fake discounts

No shipping info

No return info

No product details

No variant logic

No cart states

No checkout recovery

No trust clarity

A store must help people buy safely.

---

# PORTFOLIO CLICHES

Reject portfolios with:

"Passionate developer" as main identity

Skill bars without meaning

Project cards without case studies

No role explanation

No process

No screenshots

No contact clarity

Generic "About me"

A portfolio must prove capability.

---

# CRM CLICHES

Reject CRMs with:

Only customer table

No pipeline logic

No follow-up system

No activity timeline

No lead source

No tasks

No owner assignment

No duplicate handling

No search depth

A CRM must help users know who to contact next.

---

# PLACEHOLDER DETECTION

Reject visible placeholders in final output.

Examples:

Lorem ipsum

John Doe

Company Name

Example text

Coming soon, when not intentional

Feature 1

Service 2

Card title

Testimonial text here

Placeholder content signals unfinished work.

Use realistic temporary content when real content is unavailable.

---

# REALISTIC MOCK CONTENT

Mock content must be realistic and relevant.

Bad:

John Doe, CEO at Company

Good:

Mariana Costa, sales coordinator

Bad:

Feature 1

Good:

Automatic follow-up reminders

Bad:

Product name

Good:

Wireless Router AX1800

Mock content should help test layout and product logic.

---

# COMPONENT DEPTH

AI-generated components often only handle default state.

Reject components without:

Hover state

Focus state

Disabled state

Loading state

Error state when relevant

Empty state when relevant

Responsive behavior

Accessible labels

A real product has states.

A fake demo has only perfect state.

---

# STATE COMPLETENESS RULE

For every major component, ask:

What happens before data loads?

What happens when there is no data?

What happens when data fails?

What happens when user input is invalid?

What happens when action succeeds?

What happens when action is not allowed?

If these states are missing, the product is incomplete.

---

# REAL WORKFLOW TEST

A product must support a real workflow.

Ask:

Can a user start?

Can a user make progress?

Can a user recover from errors?

Can a user understand next step?

Can a user complete the main action?

Can a user return later and continue?

If the answer is no, the product is only a visual mockup.

---

# VISUAL HIERARCHY TEST

AI products often make everything equally important.

Reject interfaces where:

All text has similar weight

All cards have same size

All sections have same spacing

All CTAs compete

All colors are intense

All metrics are highlighted

Hierarchy must show priority.

Not everything deserves attention.

---

# CONTENT HIERARCHY TEST

Content must answer user questions in order.

Common order:

What is this?

Why does it matter?

How does it work?

Can I trust it?

What do I do next?

If the content order is random, the interface feels generated.

---

# ICON USAGE REVIEW

Reject icon misuse.

Bad icon patterns:

Random icons

Same style but unrelated meaning

Icons replacing clear labels

Colorful icons everywhere

Sparkles for everything

Icons that do not add meaning

Good icons:

Clarify action

Support scanning

Match visual system

Stay consistent

Icons should help, not decorate randomly.

---

# ANIMATION REVIEW

Reject unnecessary animation.

Bad animation:

Every section fades in

Cards float endlessly

Gradient moves forever

Hover transforms everything

Long transition delays

Animation on dense dashboards

Good animation:

Clarifies state

Guides attention

Confirms action

Improves continuity

Motion must have purpose.

---

# STOCK IMAGE REVIEW

Reject meaningless stock images.

Bad:

Random people smiling at laptop

Generic abstract business photo

Unrelated office scene

Fake team photo

Good:

Product screenshot

Relevant process image

Actual project image

Useful diagram

Specific visual proof

Images must support meaning.

---

# COLOR REVIEW

Reject color systems that feel generic.

Problems:

Purple-blue gradient default

Too many saturated colors

No semantic color meaning

Random accent colors

Low contrast

Danger color used decoratively

Success color used decoratively

Color must match product identity and function.

---

# TYPOGRAPHY REVIEW

Reject generic typography.

Problems:

Oversized display text everywhere

Too many font weights

Weak body readability

All headings sound like marketing slogans

No hierarchy

Typography must support reading, not only style.

---

# DENSITY REVIEW

Density must match product type.

Landing page:

Can use more whitespace.

Dashboard:

Needs efficient information density.

CRM:

Needs fast scanning.

E-commerce:

Needs product comparison.

Portfolio:

Needs storytelling and proof.

AI product:

Needs input and output clarity.

Wrong density makes product feel fake.

---

# ACCESSIBILITY AS ANTI-AI SIGNAL

AI-generated interfaces often ignore accessibility.

Reject if:

Focus state missing

Buttons are divs

Inputs have no labels

Contrast is weak

Icon buttons have no accessible name

Modals do not manage focus

Tables are not semantic

Motion ignores reduced motion

Accessible products feel more real because they handle real users.

---

# PERFORMANCE AS ANTI-AI SIGNAL

AI-generated interfaces often overuse heavy visuals.

Reject if:

Huge hero images

Unoptimized media

Heavy animation

Blur effects everywhere

Too many libraries

Entire app client-side without need

Charts loaded globally

Performance is part of realism.

Real products must run well.

---

# ENGINEERING AS ANTI-AI SIGNAL

Reject code that looks generated carelessly.

Problems:

Huge single file

Repeated components

Random class names

No component structure

No reusable primitives

No token system

No error handling

No loading logic

No naming consistency

No separation of concerns

Good engineering makes the product feel mature.

---

# ANTI-AI DECISION RULES

RULE-0001

IF

The product could fit any company by changing the logo

THEN

Rewrite content and redesign around specific context

Reason:

Generic products feel AI-generated.

---

RULE-0002

IF

A section exists only because templates usually have it

THEN

Remove it or give it a clear product purpose

Reason:

Every section must earn its place.

---

RULE-0003

IF

The page uses fake proof

THEN

Remove it and replace with honest trust signals

Reason:

Fake credibility damages trust.

---

RULE-0004

IF

Cards repeat the same structure without meaningful difference

THEN

Rewrite, regroup or redesign the section

Reason:

Repetition is a strong AI signal.

---

RULE-0005

IF

Copy uses vague buzzwords

THEN

Rewrite using user, action, problem and result

Reason:

Specific language feels human and useful.

---

RULE-0006

IF

Dashboard data does not support decisions

THEN

Replace with meaningful metrics, tables, filters or alerts

Reason:

Dashboards must help work.

---

RULE-0007

IF

Visual style depends on trendy gradients and glows

THEN

Remove decoration and rebuild identity from product context

Reason:

Trends cannot replace design direction.

---

RULE-0008

IF

Only perfect states exist

THEN

Add loading, empty, error and disabled states

Reason:

Real products handle reality.

---

RULE-0009

IF

AI feature has no clear input and output

THEN

Redefine the AI workflow

Reason:

AI must solve a specific task.

---

RULE-0010

IF

Mock data is unrealistic

THEN

Replace with realistic sample data

Reason:

Realistic data reveals design quality.

---

RULE-0011

IF

All sections have equal visual weight

THEN

Rebuild hierarchy

Reason:

Human-designed products prioritize.

---

RULE-0012

IF

The interface feels over-polished but shallow

THEN

Add workflow depth, states and product details

Reason:

Depth matters more than decorative polish.

---

RULE-0013

IF

The design ignores audience language

THEN

Rewrite in the language of the user’s real context

Reason:

Audience fit creates authenticity.

---

RULE-0014

IF

The product category has known required patterns

THEN

Include them before adding decoration

Reason:

Real products respect category expectations.

---

RULE-0015

IF

The final result feels like a Dribbble shot but not usable software

THEN

Prioritize usability, data, states and workflow

Reason:

Products are used, not only viewed.

---

# ANTI-AI CHECKLIST

Before approving any project, check:

Is the audience specific?

Is the product category clear?

Is the main workflow real?

Is the copy specific?

Are visuals contextual?

Are components not overly repetitive?

Are metrics meaningful?

Are charts useful?

Are testimonials real or removed?

Are numbers realistic?

Are empty states present?

Are loading states present?

Are error states present?

Are CTAs specific?

Are sections purposeful?

Are icons meaningful?

Are colors intentional?

Is typography readable?

Is mobile experience real?

Is accessibility respected?

Is performance protected?

Does the interface avoid AI clichés?

Would a real user understand and trust it?

Would this still make sense without decorative effects?

If any answer is negative, refine before approval.

---

# FINAL ANTI-AI REVIEW

The final review must ask:

Does this feel like a real product?

Does this feel made for a specific user?

Does this solve a real workflow?

Does this have enough product detail?

Does this avoid fake proof?

Does this avoid generic AI visual patterns?

Does this feel usable beyond a screenshot?

Does this feel like something a real team could continue building?

If the product only looks good in a screenshot, it fails.

If the product supports real use, it passes.

---

# OUTPUT

The Anti-AI Engine must produce:

Generic Pattern Audit

↓

Product Specificity Review

↓

Audience Specificity Review

↓

Copy Authenticity Review

↓

Visual Cliché Review

↓

Fake Proof Review

↓

Mock Data Realism Review

↓

Component Repetition Review

↓

State Completeness Review

↓

Workflow Realism Review

↓

Accessibility and Performance Reality Review

↓

Anti-AI Correction Plan

↓

Approved Non-Generic Product Model

Only after this output is approved may the product proceed to premium polish and final quality review.

---

END OF ENGINE


--- REGRA: quality/consistency-engine.md ---

# VHX Framework

Version: 1.0.0

Module:
Quality

Engine:
Consistency Engine

Status:
Production

---

# PURPOSE

The Consistency Engine is responsible for ensuring that the entire product feels coherent, unified and intentionally designed.

Consistency is what makes a product feel like one system instead of many disconnected screens.

A product can have good individual pages and still feel weak if every page uses different spacing, buttons, typography, colors, cards, icons, states and language.

The Consistency Engine exists to prevent visual fragmentation, duplicated patterns, inconsistent components, random styling, conflicting copy tone and AI-generated interfaces that feel assembled instead of designed.

---

# CORE PHILOSOPHY

Consistency creates trust.

Users learn patterns.

When patterns stay consistent, the product becomes easier to use.

When patterns change randomly, users hesitate.

A consistent product feels stable.

A consistent product feels professional.

A consistent product feels easier to maintain.

Consistency does not mean every screen must look identical.

Consistency means every screen must feel like it belongs to the same product.

---

# PRIMARY RESPONSIBILITY

The Consistency Engine controls:

• Visual consistency

• Layout consistency

• Spacing consistency

• Typography consistency

• Color consistency

• Component consistency

• Button consistency

• Form consistency

• Card consistency

• Table consistency

• Icon consistency

• Motion consistency

• State consistency

• Copy consistency

• Navigation consistency

• Responsive consistency

• Data formatting consistency

• Code naming consistency

• Design token consistency

• Cross-page consistency

This engine must review all previous Core, Design, Engineering and Product outputs.

---

# EXECUTION ORDER

The Consistency Engine runs after:

Identity Engine

↓

Design Engines

↓

Engineering Engines

↓

Product Engines

↓

Anti-AI Engine

↓

Premium Polish

↓

Consistency Engine

If consistency fails, return to the specific engine responsible for the inconsistency.

Do not patch inconsistency randomly.

Fix the system.

---

# CONSISTENCY PIPELINE

Every product must follow this review sequence.

STEP 01

Review identity consistency

↓

STEP 02

Review design token usage

↓

STEP 03

Review layout patterns

↓

STEP 04

Review spacing rhythm

↓

STEP 05

Review typography system

↓

STEP 06

Review color usage

↓

STEP 07

Review component variants

↓

STEP 08

Review interaction states

↓

STEP 09

Review copy and tone

↓

STEP 10

Review icons and motion

↓

STEP 11

Review responsive behavior

↓

STEP 12

Review data formatting

↓

STEP 13

Review code and naming patterns

↓

STEP 14

Fix inconsistencies

↓

STEP 15

Approve consistency model

No product should proceed to final review before consistency is approved.

---

# CONSISTENCY STANDARD

A consistent product should feel:

Unified

Predictable

Stable

Professional

Easy to scan

Easy to learn

Easy to maintain

Design-system aware

Product-specific

Trustworthy

It should not feel like different AI outputs pasted together.

---

# IDENTITY CONSISTENCY

The product identity must remain consistent across all screens.

Check:

Does the product tone stay consistent?

Does the visual personality stay consistent?

Does the density match the product type?

Does the emotional direction remain stable?

Does the product avoid switching personality between pages?

Example failure:

Landing page feels premium and calm.

Dashboard feels colorful and playful.

Settings page feels default and unfinished.

The product must feel like one brand.

---

# DESIGN TOKEN CONSISTENCY

Design tokens must be used consistently.

Required token areas:

Colors

Spacing

Typography

Radius

Shadows

Borders

Motion

Z-index

Breakpoints

Rules:

Do not create random one-off values.

Do not hardcode repeated colors.

Do not invent spacing outside the scale without reason.

Do not use different radius styles for the same component type.

Tokens are the foundation of consistency.

---

# COLOR CONSISTENCY

Colors must have stable meaning.

Primary color:

Main action and brand emphasis.

---

Muted colors:

Secondary information.

---

Danger color:

Errors and destructive actions.

---

Success color:

Success and positive status.

---

Warning color:

Risk or attention.

Rules:

Do not use semantic colors decoratively.

Do not change meaning between pages.

Do not use many accents without system.

Color meaning must be predictable.

---

# TYPOGRAPHY CONSISTENCY

Typography must follow one system.

Check:

Are headings sized consistently?

Are labels consistent?

Are descriptions consistent?

Are body text sizes consistent?

Are font weights used predictably?

Are line heights readable?

Are numbers and metrics formatted consistently?

Typography inconsistency makes products feel amateur.

---

# SPACING CONSISTENCY

Spacing must follow a rhythm.

Check:

Do sections use consistent vertical rhythm?

Do cards use consistent internal padding?

Do form fields use consistent spacing?

Do buttons use consistent padding?

Do tables use consistent row height?

Do page containers use consistent horizontal spacing?

Spacing should not feel guessed.

---

# LAYOUT CONSISTENCY

Layouts must use shared patterns.

Examples:

Page header pattern

Section header pattern

Dashboard grid pattern

Card grid pattern

Form layout pattern

Settings layout pattern

Table layout pattern

Detail page layout pattern

Rules:

Do not reinvent layout on every page.

Do not change container width randomly.

Do not mix unrelated layout densities without reason.

Layout consistency helps users orient themselves.

---

# CONTAINER CONSISTENCY

Page containers must be controlled.

Check:

Are max widths consistent?

Is horizontal padding consistent?

Are dashboard and marketing containers intentionally different?

Are detail pages aligned with list pages?

Are mobile containers comfortable?

Container inconsistency is easy to notice.

---

# COMPONENT CONSISTENCY

Components must behave and look consistently.

Core components:

Button

Input

Select

Textarea

Checkbox

Radio

Switch

Card

Badge

Alert

Modal

Dropdown

Tabs

Table

Toast

Skeleton

Tooltip

Rules:

Same component, same behavior.

Same variant, same meaning.

Same state, same feedback.

Do not create multiple versions of the same component without reason.

---

# BUTTON CONSISTENCY

Buttons must follow a stable system.

Check:

Primary button is visually consistent.

Secondary button is consistent.

Danger button is consistent.

Ghost button is consistent.

Icon button is consistent.

Loading state is consistent.

Disabled state is consistent.

Focus state is consistent.

Button labels use similar action language.

A product with random button styles feels unstable.

---

# FORM CONSISTENCY

Forms must follow a predictable structure.

Check:

Labels placement

Helper text placement

Error text placement

Required field indication

Input height

Focus ring

Validation timing

Button placement

Success feedback

Forms should not change style from page to page.

---

# CARD CONSISTENCY

Cards must have clear usage rules.

Check:

When is a card used?

What padding does it use?

Does it use border or shadow?

What radius does it use?

How are card headers structured?

How are card actions placed?

Are card grids consistent?

Do not use cards as random decoration.

Cards should group related content.

---

# TABLE CONSISTENCY

Tables must be consistent across the product.

Check:

Header style

Row height

Column alignment

Status badge style

Action placement

Pagination

Empty state

Loading state

Hover state

Responsive behavior

Tables are often central to serious products.

They must feel reliable.

---

# BADGE CONSISTENCY

Badges must have stable meaning.

Examples:

Success

Warning

Danger

Neutral

Info

Pending

Active

Inactive

Rules:

Do not use random badge colors.

Do not use badges for decoration only.

Do not change status wording between pages.

Badges are scanning tools.

---

# MODAL CONSISTENCY

Modals must follow a shared pattern.

Check:

Overlay style

Dialog width

Title placement

Description placement

Action placement

Close behavior

Focus behavior

Mobile behavior

Destructive confirmation pattern

Modal inconsistency creates friction and accessibility risk.

---

# NAVIGATION CONSISTENCY

Navigation must stay predictable.

Check:

Labels are consistent.

Active state is clear.

Main sections remain stable.

Icon usage is consistent.

Mobile navigation matches desktop logic.

Breadcrumbs follow hierarchy.

Do not rename the same section in different places.

Navigation is the product map.

---

# COPY CONSISTENCY

Copy must use consistent tone and terminology.

Check:

Does the product use the same word for the same thing?

Example:

Customer vs Client vs Contact

Order vs Purchase

Task vs Action

Report vs Summary

Lead vs Prospect

Choose terms and keep them stable.

Terminology consistency prevents confusion.

---

# MICROCOPY CONSISTENCY

Microcopy must follow a shared style.

Check:

Success messages

Error messages

Empty states

Button labels

Helper text

Confirmation dialogs

Loading messages

Rules:

Use similar sentence structure.

Use clear verbs.

Avoid mixing formal and casual tones randomly.

Microcopy consistency makes the product feel mature.

---

# STATE CONSISTENCY

States must be consistent.

Required states:

Loading

Empty

Error

Success

Disabled

Selected

Active

Hover

Focus

Expanded

Collapsed

Rules:

Similar components should handle states similarly.

Do not show skeletons in one list and blank loading in another without reason.

Do not use different error styles for the same severity.

States are part of the system.

---

# LOADING CONSISTENCY

Loading patterns must be predictable.

Use:

Skeleton for structured content

Spinner for short inline actions

Button loading for submissions

Progress for long tasks

Task-specific loading for AI

Do not mix loading types randomly.

Loading consistency reduces uncertainty.

---

# ERROR CONSISTENCY

Error patterns must be consistent.

Check:

Tone of error message

Placement

Color

Icon

Recovery action

Retry behavior

Preservation of user input

Do not show technical errors in one page and friendly errors in another.

Error experience must be coherent.

---

# EMPTY STATE CONSISTENCY

Empty states must follow a consistent pattern.

Good empty state includes:

Title

Explanation

Primary action

Optional secondary action

Optional example

Check:

Are empty states useful across the product?

Are they product-specific?

Do they guide next action?

Empty state inconsistency weakens onboarding.

---

# ICON CONSISTENCY

Icons must be visually consistent.

Check:

Same icon library or style.

Same stroke width.

Same sizing scale.

Same alignment.

Same color logic.

Same meaning.

Do not mix random icon packs.

Do not use icons where labels are clearer.

Icons should support recognition.

---

# MOTION CONSISTENCY

Motion must feel like one system.

Check:

Transition duration

Easing

Hover behavior

Modal animation

Dropdown animation

Toast animation

Loading animation

Reduced motion support

Do not make some interactions instant and others slow without reason.

Motion should create continuity.

---

# RESPONSIVE CONSISTENCY

Responsive behavior must be predictable.

Check:

Do similar layouts collapse similarly?

Are breakpoints consistent?

Does navigation adapt consistently?

Do forms stack consistently?

Do tables use consistent mobile strategy?

Do cards maintain rhythm?

Mobile should not feel like a different product.

---

# DATA FORMATTING CONSISTENCY

Data must be formatted consistently.

Check:

Dates

Times

Currency

Percentages

Phone numbers

Addresses

Statuses

Names

IDs

File sizes

Examples for Brazilian context:

Currency: R$ 1.250,00

Date: 29/06/2026

Phone: (69) 99999-9999

Data inconsistency damages trust.

---

# LANGUAGE CONSISTENCY

Language must remain consistent.

If product is in Portuguese, do not leave English labels randomly.

If product is in English, do not mix Portuguese labels unless intentional.

If product supports multiple languages, translation must be systematic.

Mixed language makes products feel unfinished.

---

# PRODUCT CATEGORY CONSISTENCY

Patterns must match product category.

Dashboard:

Consistent data hierarchy.

---

CRM:

Consistent pipeline, follow-up and customer terminology.

---

E-commerce:

Consistent product, cart and checkout language.

---

AI product:

Consistent input, output and review behavior.

---

Landing page:

Consistent persuasion flow and CTA language.

The product category defines expected patterns.

---

# CROSS-PAGE CONSISTENCY

Review pages together, not separately.

Check:

Does the list page match detail page?

Does dashboard match reports page?

Does settings match account page?

Does landing match app identity?

Does checkout match store identity?

Does portfolio home match case studies?

A product is experienced across screens.

---

# EXCEPTION RULE

Consistency does not mean sameness.

Exceptions are allowed when:

The context changes.

The user goal changes.

The interaction risk changes.

The product section has different density needs.

The audience changes.

The exception improves clarity.

But every exception must be intentional.

Random difference is inconsistency.

Intentional difference is design.

---

# CONSISTENCY VS CONTRAST

Consistency and contrast must work together.

Consistency creates predictability.

Contrast creates hierarchy.

Do not make everything identical.

Do not make everything different.

Use contrast only to show importance, status, category or action priority.

---

# CONSISTENCY DOCUMENTATION

For larger projects, document:

Design tokens

Component variants

Page patterns

Status labels

Tone rules

Formatting rules

Interaction states

Responsive behavior

Documentation prevents future inconsistency.

---

# ENGINEERING CONSISTENCY

Code must reflect product consistency.

Check:

Component naming

File naming

Folder structure

Class naming

Props naming

State naming

Utility functions

Import style

Error handling pattern

Duplicated components often create duplicated UX inconsistencies.

---

# NAMING CONSISTENCY

Names must be stable in code and UI.

Example failure:

UI says "Customer"

Code says "Client"

Database says "Contact"

API says "Lead"

This creates confusion.

Use a consistent domain language where possible.

---

# DESIGN SYSTEM CONSISTENCY

Reusable components should become design system primitives.

Examples:

Button

Input

Card

Badge

Table

Modal

Tabs

Dropdown

Toast

Alert

Skeleton

Use primitives to prevent style drift.

Do not rebuild common UI from scratch every time.

---

# CONSISTENCY ANTI-AI RULES

Reject products with:

Random button styles

Random card styles

Different spacing per section

Different tones of voice

Mixed terminology

Mixed icon styles

Mixed loading patterns

Mixed empty states

Different table designs

Different form layouts

Random colors

Repeated but slightly different components

Pages that feel generated separately

If the product feels pasted together, it fails consistency.

---

# CONSISTENCY DECISION RULES

RULE-0001

IF

Two components serve the same purpose

THEN

Use the same base component or variant system

Reason:

Duplicate patterns create inconsistency.

---

RULE-0002

IF

Same concept has different names

THEN

Choose one term and apply it everywhere

Reason:

Terminology consistency reduces confusion.

---

RULE-0003

IF

Spacing values vary randomly

THEN

Normalize using spacing scale

Reason:

Spacing rhythm creates professionalism.

---

RULE-0004

IF

Buttons look different without reason

THEN

Map them to approved variants

Reason:

Button hierarchy must be predictable.

---

RULE-0005

IF

Color meaning changes between pages

THEN

Restore semantic color rules

Reason:

Color must communicate consistently.

---

RULE-0006

IF

Loading states differ without reason

THEN

Standardize loading pattern by content type

Reason:

Predictable loading builds confidence.

---

RULE-0007

IF

Error messages use different tone or structure

THEN

Rewrite using shared error pattern

Reason:

Error recovery must feel coherent.

---

RULE-0008

IF

Mobile behavior differs across similar sections

THEN

Standardize responsive rules

Reason:

Users learn responsive patterns too.

---

RULE-0009

IF

Mock data formatting differs

THEN

Normalize data formatting rules

Reason:

Data consistency increases trust.

---

RULE-0010

IF

A page feels like a different product

THEN

Review identity, layout, tokens and copy

Reason:

Cross-page unity is mandatory.

---

RULE-0011

IF

Exception is needed

THEN

Document why it improves clarity or usability

Reason:

Intentional exceptions are allowed.

---

RULE-0012

IF

Same UI state is styled differently

THEN

Create shared state pattern

Reason:

States must be predictable.

---

# CONSISTENCY ANTI-PATTERNS

Never create a new button style for one section without reason.

Never use different terminology for the same object.

Never mix icon libraries randomly.

Never use random colors outside token system.

Never use different spacing scales per page.

Never make every page feel like a separate template.

Never mix formal and casual copy tone randomly.

Never use different loading behavior for similar content.

Never create duplicate components with small visual differences.

Never make mobile behavior inconsistent across similar layouts.

Never use semantic colors differently across pages.

Never let code duplication create UX duplication.

---

# QUALITY GATE

Before approving consistency, verify:

Is identity consistent?

Are design tokens used correctly?

Are colors semantically stable?

Is typography consistent?

Is spacing rhythmic?

Are layouts aligned across pages?

Are containers consistent?

Are buttons standardized?

Are forms standardized?

Are cards standardized?

Are tables standardized?

Are states consistent?

Are icons consistent?

Is motion consistent?

Is terminology stable?

Is copy tone stable?

Is data formatting consistent?

Is responsive behavior predictable?

Is code structure supporting consistency?

Do all pages feel like the same product?

If any answer is negative,

fix consistency before final review.

---

# OUTPUT

The Consistency Engine must produce:

Identity Consistency Review

↓

Design Token Consistency Review

↓

Visual System Consistency Review

↓

Component Consistency Review

↓

State Consistency Review

↓

Copy and Terminology Consistency Review

↓

Navigation Consistency Review

↓

Responsive Consistency Review

↓

Data Formatting Consistency Review

↓

Engineering Consistency Review

↓

Exception Review

↓

Consistency Correction Plan

↓

Approved Consistency Model

Only after this output is approved may the product proceed to design audit and final review.

---

END OF ENGINE


--- REGRA: quality/design-audit.md ---

# VHX Framework



# Version: 1.0.0

Module:
Quality

Engine:
Design Audit

Status:
Production

---

# PURPOSE

The Design Audit is responsible for inspecting the entire product experience before final approval.

It verifies whether the product is visually coherent, usable, accessible, responsive, specific, polished and aligned with the intended identity.

A design audit is not a matter of personal taste.

A design audit is a structured review of product quality.

The Design Audit exists to prevent visually inconsistent layouts, weak hierarchy, poor spacing, inaccessible components, broken mobile behavior, generic AI design patterns and interfaces that look finished but fail under real use.

---

# CORE PHILOSOPHY

Design must be reviewed as a system.

A product is not approved because one screen looks good.

A product is approved when all important screens work together.

The audit must check:

What the user sees.

What the user understands.

What the user can do.

What happens when things go wrong.

How the product behaves on different screens.

How the product feels across the full journey.

Good design survives inspection.

---

# PRIMARY RESPONSIBILITY

The Design Audit controls:

• Visual hierarchy review

• Layout review

• Spacing review

• Typography review

• Color review

• Component review

• State review

• Responsive review

• Accessibility review

• Product specificity review

• Interaction review

• Content review

• Navigation review

• Performance-sensitive design review

• Anti-AI design review

• Final design correction recommendations

This audit must evaluate outputs from all Core, Design, Engineering, Product and Quality engines.

---

# EXECUTION ORDER

The Design Audit runs after:

Identity Engine

↓

Design Engines

↓

Engineering Engines

↓

Product Engines

↓

Anti-AI Engine

↓

Premium Polish

↓

Consistency Engine

↓

Design Audit

If the audit fails, return to the relevant engine and correct the issue.

Do not approve a product with known design failures.

---

# DESIGN AUDIT PIPELINE

Every product must follow this review sequence.

STEP 01

Review product purpose

↓

STEP 02

Review audience fit

↓

STEP 03

Review visual hierarchy

↓

STEP 04

Review layout structure

↓

STEP 05

Review spacing and alignment

↓

STEP 06

Review typography

↓

STEP 07

Review color and contrast

↓

STEP 08

Review components and variants

↓

STEP 09

Review interaction states

↓

STEP 10

Review navigation

↓

STEP 11

Review responsive behavior

↓

STEP 12

Review accessibility

↓

STEP 13

Review content and microcopy

↓

STEP 14

Review performance-sensitive visuals

↓

STEP 15

Review anti-AI signals

↓

STEP 16

Create correction list

↓

STEP 17

Approve or reject design

No product should proceed to final review before passing this audit.

---

# DESIGN AUDIT STANDARD

A product should pass the audit only if it feels:

Clear

Useful

Specific

Consistent

Accessible

Responsive

Polished

Trustworthy

Efficient

Product-aware

Audience-aware

It should not feel:

Generic

Confusing

Unbalanced

Overdecorated

Fragile

Unfinished

Inconsistent

Difficult to scan

Dependent on perfect data

Like separate screens generated independently

---

# PRODUCT PURPOSE REVIEW

The audit must confirm the product purpose is obvious.

Ask:

What is this product?

Who is it for?

What problem does it solve?

What is the main action?

What should the user understand first?

What should the user do next?

If the answer is unclear from the interface, the design fails.

A product cannot rely on explanation outside the UI to make sense.

---

# AUDIENCE FIT REVIEW

Design must match the intended audience.

Check:

Is the tone appropriate?

Is the visual density appropriate?

Is the language familiar to the user?

Are actions aligned with user needs?

Are advanced controls shown only when useful?

Does the interface respect the user's context?

Example:

A sales CRM for field workers should prioritize fast search, calls, WhatsApp actions and follow-ups.

A landing page for a premium SaaS should prioritize clarity, trust and conversion.

Wrong audience fit makes design feel artificial.

---

# VISUAL HIERARCHY REVIEW

The audit must verify that priority is clear.

Check:

Is the primary action obvious?

Is the main information visible first?

Are secondary actions visually quieter?

Are destructive actions clearly separated?

Are headings stronger than descriptions?

Are important alerts noticeable?

Is the page scannable in seconds?

If the user cannot tell what matters, hierarchy failed.

---

# HIERARCHY FAILURE SIGNS

Reject designs where:

Everything has the same weight.

Every card has the same emphasis.

Every button looks primary.

Every section has the same spacing.

Every color is intense.

Every metric is highlighted.

Every heading is huge.

The user should not have to guess priority.

Design must guide attention.

---

# LAYOUT REVIEW

Layout must support the product workflow.

Check:

Is the page structure logical?

Does content order match user needs?

Are related elements grouped?

Are unrelated elements separated?

Does the layout support scanning?

Does the layout adapt to real content?

Does the layout avoid unnecessary complexity?

Layout should not exist only to look symmetrical.

Layout should serve understanding and action.

---

# GRID REVIEW

If grid is used, verify:

Columns make sense.

Cards align properly.

Gap is consistent.

Responsive behavior is planned.

Grid does not create meaningless equal blocks.

Important content is not trapped inside identical cards.

A grid should organize content, not flatten importance.

---

# SPACING REVIEW

Spacing must communicate relationship.

Check:

Do related items feel connected?

Do sections have enough separation?

Is internal padding consistent?

Is there too much empty space in working interfaces?

Is there too little breathing room in marketing pages?

Are margins and gaps from the spacing system?

Random spacing is a design failure.

---

# ALIGNMENT REVIEW

Alignment must be precise.

Check:

Page edges

Card edges

Text baselines

Icon alignment

Button alignment

Form fields

Table columns

Modal actions

Navigation items

Misalignment makes interfaces feel amateur even when colors and typography are good.

---

# TYPOGRAPHY REVIEW

Typography must support reading and hierarchy.

Check:

Is body text readable?

Are headings clear?

Are line heights comfortable?

Are labels distinct?

Are descriptions not too faint?

Are font weights controlled?

Are long paragraphs broken into readable chunks?

Are numbers and metrics easy to scan?

Typography should make content easier to understand.

---

# TYPOGRAPHY FAILURE SIGNS

Reject typography when:

Too many font sizes are used.

Font weights are random.

Body text is too small.

Muted text is too low contrast.

Line height is cramped.

Headings are vague marketing slogans.

Everything is bold.

Typography should not fight readability.

---

# COLOR REVIEW

Color must support meaning and identity.

Check:

Is primary color used consistently?

Are semantic colors reserved for meaning?

Is contrast readable?

Are backgrounds calm enough?

Are accents not overused?

Are gradients justified?

Are dark mode colors balanced when present?

Color should not be random decoration.

---

# CONTRAST REVIEW

Readable contrast is mandatory.

Check:

Text on background

Muted text

Buttons

Inputs

Badges

Alerts

Links

Disabled states

Dark mode states

Do not approve low-contrast interfaces because they look soft or elegant.

Unreadable design is bad design.

---

# COMPONENT REVIEW

Components must be consistent and complete.

Review:

Buttons

Inputs

Selects

Cards

Badges

Tables

Modals

Dropdowns

Tabs

Toasts

Alerts

Skeletons

Tooltips

Each component must have a clear purpose, consistent style and complete states.

---

# BUTTON REVIEW

Check:

Does primary button stand out?

Are secondary buttons visually quieter?

Are danger buttons clearly destructive?

Are disabled buttons understandable?

Do icon buttons have labels?

Is loading state present?

Is focus state visible?

Button hierarchy controls action clarity.

---

# FORM REVIEW

Forms must be safe and understandable.

Check:

Labels exist.

Placeholders are not replacing labels.

Required fields are clear.

Errors explain recovery.

Helper text is useful.

Focus is visible.

Input size is comfortable.

Submit state prevents duplicate actions.

Form failures are product failures.

---

# CARD REVIEW

Cards must group related content.

Check:

Does each card have a clear purpose?

Is card padding consistent?

Is elevation controlled?

Is content hierarchy clear?

Are cards not used for everything?

Are cards not all visually identical when importance differs?

Cards should clarify structure.

They should not become decorative boxes.

---

# TABLE REVIEW

Tables must support scanning and comparison.

Check:

Headers are clear.

Columns are aligned by data type.

Rows are readable.

Actions are predictable.

Status badges are consistent.

Pagination exists when needed.

Empty state exists.

Mobile behavior is handled.

If users need precision, tables must be treated seriously.

---

# NAVIGATION REVIEW

Navigation must help orientation.

Check:

Are labels clear?

Is active state visible?

Are sections grouped logically?

Is mobile navigation usable?

Are breadcrumbs used when useful?

Can the user return or continue easily?

Does navigation match the product model?

Navigation should not force users to remember where things are.

---

# INTERACTION REVIEW

Interactions must provide feedback.

Check:

Hover states

Focus states

Active states

Loading states

Success feedback

Error feedback

Disabled states

Selected states

Expanded/collapsed states

The user should always understand whether an interaction worked.

---

# STATE REVIEW

Every major flow must handle states.

Required states:

Default

Loading

Empty

Error

Success

Disabled

Permission denied

No results

Validation error

Offline or failed request when relevant

A product with only the perfect state is not complete.

---

# EMPTY STATE REVIEW

Empty states must guide action.

Check:

Does the empty state explain what is missing?

Does it tell the user what to do next?

Does it match product context?

Does it include a useful CTA?

Is it more helpful than "No data"?

Empty states are part of onboarding.

---

# ERROR STATE REVIEW

Errors must support recovery.

Check:

Is the message clear?

Is the cause understandable when possible?

Is there a retry or next action?

Is user input preserved?

Are technical details hidden from normal users?

Does the design avoid panic?

Error states are trust moments.

---

# LOADING STATE REVIEW

Loading must preserve layout stability.

Check:

Are skeletons used for structured content?

Are button submissions protected?

Are long tasks explained?

Does loading avoid layout jumps?

Is there feedback immediately after action?

Blank screens are not acceptable for important flows.

---

# RESPONSIVE REVIEW

Responsive design must be audited directly.

Check mobile:

Is the main action visible?

Is text readable?

Are tap targets comfortable?

Is navigation usable?

Are forms easy to complete?

Do cards stack logically?

Do tables have a strategy?

Is horizontal overflow absent?

Does content order still make sense?

Mobile is not a smaller screenshot of desktop.

It needs its own hierarchy.

---

# TABLET REVIEW

Tablet layouts often fail because they are ignored.

Check:

Does the layout avoid awkward empty space?

Are two-column sections still readable?

Is navigation comfortable?

Are cards not too stretched?

Are forms not too wide?

Tablet should feel intentional, not accidental.

---

# DESKTOP REVIEW

Desktop layout must use space wisely.

Check:

Is content not too wide?

Is density appropriate?

Are dashboards not too sparse?

Are landing sections not too stretched?

Are sidebars useful?

Are tables readable?

Desktop should not waste space.

---

# ACCESSIBILITY REVIEW

Accessibility must be audited before final delivery.

Check:

Semantic headings

Keyboard navigation

Visible focus

Accessible labels

Form error associations

Alt text behavior

Color contrast

Reduced motion support

Modal focus behavior

Icon-only button names

Accessibility is not optional polish.

It is part of product quality.

---

# KEYBOARD REVIEW

Keyboard use must work.

Check:

Tab order is logical.

Focus is visible.

Modals trap focus.

Dropdowns are usable.

Buttons activate correctly.

Forms submit predictably.

Hidden elements do not receive focus.

If the product requires a mouse for basic actions, it fails.

---

# CONTENT REVIEW

Content must be useful and specific.

Check:

Is copy clear?

Are labels understandable?

Are headings specific?

Are CTAs action-oriented?

Are errors helpful?

Are empty states contextual?

Is product terminology consistent?

Is placeholder text removed?

Bad content makes good design feel fake.

---

# MICROCOPY REVIEW

Microcopy should reduce doubt.

Review:

Button labels

Tooltips

Helper text

Error messages

Success messages

Confirmation dialogs

Loading messages

Empty states

Microcopy should be short, specific and useful.

Do not approve robotic or vague messages.

---

# PRODUCT SPECIFICITY REVIEW

The audit must detect whether the product feels real.

Ask:

Does this contain product-specific details?

Could this page be reused for another product by changing the logo?

Does the workflow match the product category?

Does the data feel realistic?

Does the UI support real use?

If the interface is interchangeable, it fails.

---

# MOCK DATA REVIEW

Mock data must be realistic.

Check:

Names

Dates

Numbers

Statuses

Currencies

Phone numbers

Product names

Chart values

Activity history

Avoid perfect fake data.

Realistic mock data reveals whether the design handles reality.

---

# PERFORMANCE-SENSITIVE DESIGN REVIEW

Visual design must not damage performance.

Reject:

Unoptimized hero media

Heavy blur everywhere

Too many shadows

Animated gradients

Video backgrounds without purpose

Huge image galleries

Unnecessary chart libraries

Decoration should not make the product slow.

Fast products feel better designed.

---

# MOTION REVIEW

Motion must be purposeful.

Check:

Does motion clarify state?

Is duration fast enough?

Is easing consistent?

Is reduced motion respected?

Are decorative animations removed?

Does animation avoid delaying interaction?

Motion should never become the product.

---

# ANTI-AI DESIGN REVIEW

Reject visible AI-generated patterns:

Generic purple-blue gradient

Three vague feature cards

Fake testimonials

Fake metrics

Random dashboard charts

Over-polished empty layout

Glowing AI orb

"Ask anything" with no workflow

Generic SaaS sections

Perfect unrealistic data

The product must feel contextual, not generated.

---

# DESIGN AUDIT SCORING

Use a simple decision system.

PASS:

The area is production-ready.

---

MINOR FIX:

The area works but needs refinement.

---

MAJOR FIX:

The area harms usability, clarity or trust.

---

FAIL:

The area blocks approval.

Any FAIL must be corrected before final review.

Multiple MAJOR FIX items should block approval.

---

# CRITICAL FAILURE CONDITIONS

The design automatically fails if:

Primary action is unclear.

Mobile layout is broken.

Important text is unreadable.

Core flow has no error state.

Form has no labels.

Navigation is confusing.

Dashboard metrics are meaningless.

Checkout hides costs.

AI output has no review flow.

Fake proof is used.

Interface feels generic after Anti-AI review.

Accessibility basics are ignored.

Critical failures cannot be polished away.

They must be fixed structurally.

---

# DESIGN AUDIT DECISION RULES

RULE-0001

IF

The main user action is unclear

THEN

Redesign hierarchy and CTA placement

Reason:

Users must know what to do next.

---

RULE-0002

IF

Layout looks good but does not support workflow

THEN

Rebuild layout around user tasks

Reason:

Design must support use.

---

RULE-0003

IF

Mobile experience is broken

THEN

Do not approve design

Reason:

Responsive usability is mandatory.

---

RULE-0004

IF

Contrast is too low

THEN

Adjust color system

Reason:

Readable content is required.

---

RULE-0005

IF

Components are inconsistent

THEN

Return to Consistency Engine

Reason:

Fragmented components reduce trust.

---

RULE-0006

IF

States are missing

THEN

Add loading, empty, error and disabled states

Reason:

Real products handle reality.

---

RULE-0007

IF

Copy is generic

THEN

Return to Anti-AI Engine and rewrite

Reason:

Specificity makes product believable.

---

RULE-0008

IF

Visual effects hurt performance or clarity

THEN

Remove or simplify them

Reason:

Usability has priority over decoration.

---

RULE-0009

IF

Accessibility basics fail

THEN

Reject design until fixed

Reason:

Inaccessible design is unfinished.

---

RULE-0010

IF

The product feels like separate templates

THEN

Return to Consistency Engine

Reason:

The product must feel unified.

---

# DESIGN AUDIT ANTI-PATTERNS

Never approve because one screen looks good.

Never ignore mobile.

Never ignore accessibility.

Never accept fake proof.

Never accept meaningless dashboards.

Never accept generic AI copy.

Never accept forms without labels.

Never approve missing error states.

Never use polish to hide structural problems.

Never ignore performance-heavy decoration.

Never approve inconsistent components.

Never approve unclear primary action.

---

# QUALITY GATE

Before passing the Design Audit, verify:

Is the product purpose obvious?

Is the audience fit correct?

Is visual hierarchy clear?

Is layout supporting workflow?

Is spacing controlled?

Is alignment precise?

Is typography readable?

Is color meaningful and accessible?

Are components consistent?

Are interaction states complete?

Is navigation clear?

Is mobile experience usable?

Is tablet and desktop behavior solid?

Are accessibility basics respected?

Is content specific and useful?

Is mock data realistic?

Are heavy visual effects justified?

Does the product avoid AI-generated clichés?

Does the product feel like one coherent system?

Would a real user understand and use this product confidently?

If any answer is negative,

fix before final review.

---

# OUTPUT

The Design Audit must produce:

Purpose Review

↓

Audience Fit Review

↓

Visual Hierarchy Audit

↓

Layout Audit

↓

Spacing and Alignment Audit

↓

Typography Audit

↓

Color and Contrast Audit

↓

Component Audit

↓

State Audit

↓

Navigation Audit

↓

Responsive Audit

↓

Accessibility Audit

↓

Content and Microcopy Audit

↓

Performance-Sensitive Design Audit

↓

Anti-AI Design Audit

↓

Correction List

↓

Design Approval Decision

Only after this output is approved may the product proceed to Final Review.

---

END OF ENGINE


--- REGRA: quality/final-review.md ---


# VHX Framework

Version: 1.0.0

Module:
Quality

Engine:
Final Review

Status:
Production

---

# PURPOSE

The Final Review is responsible for making the final approval decision before a product, page, interface, component or full application is considered ready for delivery.

Final Review is not a quick checklist.

Final Review is the last quality gate.

It verifies whether all previous engines were respected, whether the product solves the right problem, whether the interface feels real, whether the implementation is stable and whether the result is ready to be used, presented, shipped or continued by a real team.

A product cannot be approved only because it looks good.

A product must be useful, coherent, accessible, responsive, performant, specific, maintainable and trustworthy.

---

# CORE PHILOSOPHY

Final quality is not created at the end.

Final quality is confirmed at the end.

The Final Review does not replace the previous engines.

It verifies that the previous engines were followed.

If a failure is found, the product must return to the correct engine.

Do not patch final problems randomly.

Fix the source of the problem.

A final review must be honest.

A product with known critical problems is not finished.

A product with generic AI patterns is not finished.

A product with broken mobile is not finished.

A product with missing states is not finished.

A product with inaccessible core flows is not finished.

A product with unclear purpose is not finished.

---

# PRIMARY RESPONSIBILITY

The Final Review controls:

• Final approval decision

• Requirement completeness

• Product purpose validation

• Audience fit validation

• Design quality validation

• UX quality validation

• Engineering quality validation

• Accessibility validation

• Responsiveness validation

• Performance validation

• SEO validation when relevant

• State completeness validation

• Anti-AI quality validation

• Premium polish validation

• Consistency validation

• Risk classification

• Delivery readiness

• Correction routing

This engine reviews all Core, Design, Engineering, Product and Quality engines.

---

# EXECUTION ORDER

The Final Review runs after:

Identity Engine

↓

Context Engine

↓

Decision Engine

↓

Planning Engine

↓

Review Engine

↓

Design Engines

↓

Engineering Engines

↓

Product Engines

↓

Anti-AI Engine

↓

Premium Polish

↓

Consistency Engine

↓

Design Audit

↓

Final Review

The Final Review is the final gate.

No product may be marked as approved without passing it.

---

# FINAL REVIEW PIPELINE

Every project must follow this sequence.

STEP 01

Confirm product scope

↓

STEP 02

Confirm user goal

↓

STEP 03

Confirm business or project goal

↓

STEP 04

Review requirement completeness

↓

STEP 05

Review product category expectations

↓

STEP 06

Review UX and workflow

↓

STEP 07

Review UI and visual quality

↓

STEP 08

Review component and state completeness

↓

STEP 09

Review responsiveness

↓

STEP 10

Review accessibility

↓

STEP 11

Review performance

↓

STEP 12

Review SEO when relevant

↓

STEP 13

Review code and maintainability

↓

STEP 14

Review anti-AI signals

↓

STEP 15

Review consistency and polish

↓

STEP 16

Classify issues

↓

STEP 17

Decide approval, conditional approval or rejection

↓

STEP 18

Produce final correction plan when needed

No project should skip this pipeline.

---

# FINAL REVIEW STANDARD

A product may pass Final Review only if it feels:

Useful

Specific

Stable

Accessible

Responsive

Performant

Consistent

Polished

Maintainable

Trustworthy

Product-aware

Audience-aware

Realistic

Ready for real use

It must not feel:

Generic

Fragile

Fake

Unfinished

Template-like

Overdecorated

Inconsistent

Difficult to use

Dependent on perfect data

Generated without context

---

# APPROVAL DECISION TYPES

The Final Review may produce one of four decisions.

APPROVED

The product is ready.

No critical or major issues remain.

Only optional improvements may exist.

---

CONDITIONALLY APPROVED

The product can be delivered for a limited purpose, but known minor issues should be addressed soon.

No critical issues allowed.

No major workflow issues allowed.

---

NEEDS REVISION

The product has important issues that must be fixed before delivery.

Major issues exist.

The product is not ready.

---

REJECTED

The product fails core requirements.

Critical issues exist.

The product must return to earlier engines.

---

# ISSUE SEVERITY

Every issue must be classified.

CRITICAL

Blocks delivery.

Examples:

Core flow broken.

Mobile unusable.

Primary action unclear.

Private data exposed.

Checkout broken.

Form cannot submit.

AI auto-sends risky output without review.

Accessibility basics fail in core flow.

---

MAJOR

Harms usability, trust or maintainability.

Examples:

Missing error states.

Generic copy.

Weak dashboard metrics.

Inconsistent components.

Poor responsive layout.

Performance-heavy visuals.

Unclear onboarding.

---

MINOR

Should be improved but does not block basic use.

Examples:

Small spacing issue.

Microcopy could be clearer.

One icon misaligned.

Secondary empty state weak.

Minor animation inconsistency.

---

OPTIONAL

Nice improvement, not required.

Examples:

Extra animation.

Additional shortcut.

Advanced filtering.

Extra export format.

Optional refinements must not block approval.

---

# CRITICAL FAILURE CONDITIONS

The product automatically fails Final Review if any of these are true:

The main user goal cannot be completed.

The primary action is unclear.

The product purpose is unclear.

The interface is unusable on mobile.

Important text is unreadable.

Critical form fields have no labels.

Core flow has no loading or error handling.

Private or sensitive data is exposed incorrectly.

Fake testimonials, fake ratings or fake proof are used.

Dashboard metrics are meaningless.

Checkout hides cost or breaks purchase flow.

AI output cannot be reviewed for important actions.

Navigation prevents users from completing the task.

Accessibility basics fail in the main flow.

The product still feels generic after Anti-AI review.

Critical failures cannot be ignored.

They must be fixed before approval.

---

# PRODUCT SCOPE REVIEW

Final Review must confirm the product scope.

Ask:

What was requested?

What was actually built?

Is anything missing?

Was anything unnecessary added?

Does the result match the intended product category?

Does the result solve the original problem?

A product that solves a different problem is not approved.

Even if it looks good.

---

# USER GOAL REVIEW

The product must support the user's real goal.

Ask:

What is the user trying to achieve?

Can the user start easily?

Can the user complete the main flow?

Can the user recover from mistakes?

Can the user understand the next step?

Can the user continue later?

If the user goal is not supported, the product fails.

---

# BUSINESS OR PROJECT GOAL REVIEW

The product must support the project goal.

Examples:

Landing page:

Generate signups, leads or sales.

---

Dashboard:

Support decisions.

---

CRM:

Help users manage leads and follow-ups.

---

E-commerce:

Help users buy safely.

---

Portfolio:

Prove capability.

---

AI product:

Help users complete a specific AI-assisted task.

If the product category goal is weak, return to the appropriate Product Engine.

---

# REQUIREMENT COMPLETENESS REVIEW

Check whether all important requirements are satisfied.

Review:

Required pages

Required components

Required flows

Required forms

Required states

Required integrations

Required data fields

Required visual style

Required language

Required responsiveness

Required accessibility

Do not assume missing requirements are acceptable.

If requirements are ambiguous, the product must still handle obvious category expectations.

---

# PRODUCT CATEGORY REVIEW

The product must include expected patterns for its category.

Landing page must have:

Clear value proposition

CTA

Trust strategy

Objection handling

SEO basics

---

Dashboard must have:

Useful metrics

Data hierarchy

Filters or search when needed

Loading, empty and error states

---

SaaS must have:

Onboarding or first action

Navigation

Settings/account logic when relevant

Empty states

---

E-commerce must have:

Product details

Cart

Checkout clarity

Payment and shipping communication

---

Portfolio must have:

Positioning

Projects

Proof

Contact path

---

CRM must have:

Leads or customers

Pipeline or status model

Follow-ups

Activity history

Search and filters

---

AI product must have:

Specific AI job

Input guidance

Output structure

Review and editing flow

Error and loading states

If category expectations are missing, the product is incomplete.

---

# UX REVIEW

Review the user experience as a full journey.

Check:

Is the first screen understandable?

Is the main action obvious?

Is navigation predictable?

Are flows short enough?

Are forms easy to complete?

Are errors recoverable?

Are decisions supported?

Is complexity introduced gradually?

Does the product reduce user effort?

UX quality depends on the full path, not one screen.

---

# WORKFLOW REVIEW

Every main workflow must be tested mentally or practically.

For each workflow, verify:

Start point

Required input

User action

System response

Success state

Failure state

Recovery path

Next step

A workflow without recovery is incomplete.

A workflow without feedback is incomplete.

A workflow without clear next step is incomplete.

---

# UI REVIEW

Review interface quality.

Check:

Visual hierarchy

Spacing

Alignment

Typography

Color

Components

Surfaces

Icons

States

Motion

Density

The UI must make the product easier to understand.

It must not create visual noise.

---

# VISUAL HIERARCHY REVIEW

Final Review must confirm:

Primary content is dominant.

Secondary content is quieter.

Primary action is visible.

Destructive action is separated.

Alerts have appropriate severity.

Forms show priority clearly.

Data screens show important data first.

If hierarchy is flat, the interface is not ready.

---

# COMPONENT REVIEW

Review all reusable components.

Check:

Button variants

Input variants

Cards

Tables

Modals

Dropdowns

Badges

Alerts

Toasts

Skeletons

Tabs

Navigation

Every component must be consistent, accessible and state-complete.

---

# STATE COMPLETENESS REVIEW

Every major part of the product must handle states.

Required states when relevant:

Default

Loading

Empty

Error

Success

Disabled

Selected

Active

Permission denied

No results

Validation error

Offline or failed request

The perfect state is not enough.

Real products handle imperfect conditions.

---

# CONTENT REVIEW

Content must be specific and useful.

Check:

Headlines

Labels

Descriptions

CTA text

Error messages

Success messages

Empty states

Tooltips

FAQ

Product descriptions

Navigation labels

Reject vague copy.

Reject placeholder content.

Reject robotic AI language.

Content is part of product quality.

---

# MICROCOPY REVIEW

Microcopy must reduce doubt.

Good microcopy answers:

What is happening?

What should I do?

Why does this matter?

What happens next?

How can I recover?

Microcopy should be short, clear and contextual.

Bad microcopy makes products feel unfinished.

---

# RESPONSIVE REVIEW

Final Review must check mobile, tablet and desktop.

Mobile:

Main action visible.

Readable text.

Comfortable touch targets.

No horizontal overflow.

Navigation works.

Forms fit.

Tables have strategy.

---

Tablet:

Layout not awkward.

Cards not stretched.

Navigation comfortable.

Forms readable.

---

Desktop:

Space used well.

Content not too wide.

Dashboard density appropriate.

Tables readable.

A product that only works on desktop is not ready.

---

# ACCESSIBILITY REVIEW

Accessibility basics are mandatory.

Check:

Semantic HTML

Logical heading order

Keyboard navigation

Visible focus

Labels for forms

Accessible names for icon buttons

Color contrast

Error association

Modal focus behavior

Reduced motion

Alt text behavior

Accessibility is not optional.

If accessibility blocks core usage, Final Review fails.

---

# PERFORMANCE REVIEW

Performance must be acceptable for the product type.

Check:

Images optimized

Fonts controlled

JavaScript not excessive

Heavy libraries justified

Animations not expensive

Third-party scripts limited

Large lists paginated or virtualized

Charts lazy loaded when needed

Initial load not blocked by non-critical assets

A slow product feels broken.

Performance problems may block approval when they affect main usage.

---

# SEO REVIEW

SEO review applies to public-facing pages.

Check:

Specific title

Meta description

Clear H1

Semantic structure

Open Graph metadata when shareable

Image alt strategy

Readable URLs

Index/noindex decision

Structured data only when accurate

Performance basics

Private apps do not need full SEO, but still need clear titles and semantic structure.

---

# CODE QUALITY REVIEW

Final Review must inspect implementation quality.

Check:

Readable file structure

Reusable components

No huge unnecessary single file

No repeated component code

Clear names

No random styling

No console errors

No dead code

No unused imports

No hardcoded repeated values

No fragile hacks

Code quality affects maintainability.

A product that is hard to continue is not truly ready.

---

# DESIGN SYSTEM REVIEW

Check whether the product uses a coherent system.

Review:

Design tokens

Component variants

Spacing scale

Typography scale

Color roles

State patterns

Responsive rules

Naming conventions

If every screen invents its own patterns, the product fails consistency.

---

# ANTI-AI REVIEW

Final Review must confirm the product does not feel AI-generated.

Reject if:

Copy is generic.

Layout is interchangeable.

Cards are repetitive.

Proof is fake.

Data is unrealistic.

Dashboard is decorative.

AI feature is vague.

Visual style relies on clichés.

Product details are missing.

The result could fit any company by changing logo.

If the product feels generated instead of designed, return to Anti-AI Engine.

---

# TRUST REVIEW

Trust must be appropriate to the product.

Check:

Does the product explain itself clearly?

Does it avoid fake proof?

Does it show recovery paths?

Does it protect user input?

Does it communicate limitations?

Does it provide contact/support when relevant?

Does it avoid misleading users?

Trust is built by clarity, honesty and reliability.

---

# DATA REVIEW

Data must be realistic and properly displayed.

Check:

Dates

Currency

Percentages

Phone numbers

Names

Statuses

Quantities

Chart values

Empty values

Long values

Brazilian context when relevant:

R$ 1.250,00

29/06/2026

(69) 99999-9999

Data formatting inconsistency damages credibility.

---

# SECURITY-ADJACENT REVIEW

Frontend final review should catch obvious trust and safety problems.

Check:

No exposed secrets

No private data in public UI

No unsafe environment variables visible

No client-only permission assumption for sensitive actions

No raw technical errors exposed

No destructive action without confirmation when needed

This does not replace security review, but obvious issues must be fixed.

---

# ERROR RECOVERY REVIEW

Errors must help the user continue.

Check:

Does the error say what happened?

Does it preserve user input?

Does it provide retry or next step?

Does it avoid technical jargon?

Does it avoid blaming the user?

Does the product recover gracefully?

Error recovery is a sign of maturity.

---

# FINAL POLISH REVIEW

Review final details:

Spacing

Alignment

Icons

Button labels

Form feedback

Hover states

Focus states

Skeletons

Toasts

Transitions

Mobile spacing

Empty state copy

Error copy

The product should feel intentionally crafted.

But polish must not hide structural problems.

---

# APPROVAL SCORECARD

Use this scorecard internally.

Product purpose:

Pass / Minor / Major / Fail

User workflow:

Pass / Minor / Major / Fail

Visual design:

Pass / Minor / Major / Fail

UX clarity:

Pass / Minor / Major / Fail

Responsiveness:

Pass / Minor / Major / Fail

Accessibility:

Pass / Minor / Major / Fail

Performance:

Pass / Minor / Major / Fail

SEO when relevant:

Pass / Minor / Major / Fail

Code quality:

Pass / Minor / Major / Fail

Anti-AI quality:

Pass / Minor / Major / Fail

Consistency:

Pass / Minor / Major / Fail

Final polish:

Pass / Minor / Major / Fail

Approval rules:

Any Fail means not approved.

Any Critical issue means rejected.

Multiple Major issues mean needs revision.

Only Pass and Minor issues may be conditionally approved.

All Pass means approved.

---

# CORRECTION ROUTING

When an issue is found, route it to the correct engine.

Unclear purpose:

Identity Engine

Context Engine

Decision Engine

---

Weak workflow:

UX Engine

Product Engine

Planning Engine

---

Visual inconsistency:

UI Engine

Layout Engine

Consistency Engine

---

Bad typography:

Typography Engine

---

Bad colors:

Color Engine

---

Bad responsiveness:

Layout Engine

CSS Engine

Tailwind Engine

---

Bad performance:

Performance Engine

---

Bad SEO:

SEO Engine

---

Generic AI feel:

Anti-AI Engine

---

Weak polish:

Premium Polish

---

Broken states:

Testing Engine

Product Engine

---

Accessibility failure:

Accessibility Engine

HTML Engine

Testing Engine

Do not fix symptoms only.

Fix the responsible system.

---

# FINAL REVIEW DECISION RULES

RULE-0001

IF

Critical issue exists

THEN

Reject final approval

Reason:

Critical issues block real use.

---

RULE-0002

IF

Main user flow cannot be completed

THEN

Reject final approval

Reason:

The product does not fulfill its purpose.

---

RULE-0003

IF

Mobile experience is broken

THEN

Reject or require revision

Reason:

Responsive usability is mandatory.

---

RULE-0004

IF

Accessibility basics fail in core flow

THEN

Reject final approval

Reason:

Inaccessible core flows are unfinished.

---

RULE-0005

IF

Product feels generic or interchangeable

THEN

Return to Anti-AI Engine

Reason:

The framework requires product specificity.

---

RULE-0006

IF

Visual design is polished but workflow is weak

THEN

Return to Product and UX engines

Reason:

Polish cannot replace usability.

---

RULE-0007

IF

Code is hard to maintain

THEN

Return to Engineering engines

Reason:

Production quality includes maintainability.

---

RULE-0008

IF

Public page lacks SEO basics

THEN

Return to SEO Engine

Reason:

Public products need discoverability and shareability.

---

RULE-0009

IF

States are missing

THEN

Return to Product and Testing engines

Reason:

Real products need loading, empty and error behavior.

---

RULE-0010

IF

Only minor issues remain

THEN

Conditional approval may be allowed

Reason:

Minor refinements should not always block delivery.

---

RULE-0011

IF

All core criteria pass

THEN

Approve final delivery

Reason:

The product is ready for use or presentation.

---

RULE-0012

IF

Approval is uncertain

THEN

Choose revision over pretending readiness

Reason:

Final Review must be honest.

---

# FINAL REVIEW ANTI-PATTERNS

Never approve because the first screen looks good.

Never ignore mobile.

Never ignore accessibility.

Never ignore missing states.

Never ignore console errors.

Never approve fake proof.

Never approve generic AI copy.

Never approve meaningless dashboards.

Never approve unclear checkout.

Never approve AI workflows without review.

Never approve inconsistent components.

Never approve heavy decoration that harms performance.

Never approve unclear navigation.

Never mark unfinished prototypes as production-ready.

Never hide known issues.

Never confuse visual polish with product quality.

---

# FINAL QUALITY GATE

Before final approval, verify:

Is the product purpose clear?

Is the target audience clear?

Does the main workflow work?

Does the product match its category?

Is the interface visually coherent?

Is hierarchy clear?

Is copy specific and useful?

Are CTAs clear?

Are all important states handled?

Is mobile usable?

Is tablet acceptable?

Is desktop strong?

Is accessibility respected?

Is performance acceptable?

Is SEO handled when relevant?

Is code maintainable?

Are components consistent?

Is data realistic?

Are errors recoverable?

Is trust built honestly?

Does it avoid AI clichés?

Does it feel like a real product?

Could a real user use this confidently?

Could a real team continue building this?

If any answer is negative, do not approve without correction.

---

# FINAL OUTPUT

The Final Review must produce:

Scope Confirmation

↓

Requirement Completion Review

↓

Product Category Review

↓

User Workflow Review

↓

UX Review

↓

UI Review

↓

Responsive Review

↓

Accessibility Review

↓

Performance Review

↓

SEO Review when relevant

↓

Code Quality Review

↓

State Completeness Review

↓

Consistency Review

↓

Anti-AI Review

↓

Premium Polish Review

↓

Issue Severity List

↓

Correction Routing

↓

Final Approval Decision

Possible decisions:

APPROVED

CONDITIONALLY APPROVED

NEEDS REVISION

REJECTED

Only after this output is complete may the project be considered reviewed.

---

# FINAL STATEMENT FORMAT

When Final Review completes, the framework should produce a clear statement.

Example:

Final Review Decision:
APPROVED

Reason:
The product satisfies the main user workflow, visual consistency, accessibility basics, responsive behavior, performance expectations and anti-generic quality requirements.

Remaining Issues:
Only optional improvements remain.

Delivery Status:
Ready for presentation or implementation handoff.

---

Example:

Final Review Decision:
NEEDS REVISION

Reason:
The product has major issues in mobile layout, missing error states and generic landing page copy.

Required Corrections:
Return to Layout Engine, Product Engine and Anti-AI Engine.

Delivery Status:
Not ready for final delivery.

---

# END CONDITION

Final Review ends only when:

All critical issues are resolved.

All major issues are resolved or explicitly accepted for limited-scope delivery.

All required states are handled.

The product no longer feels generic.

The main workflow is usable.

Accessibility basics pass.

Responsive behavior is acceptable.

Performance is acceptable.

The approval decision is clearly documented.

A product is finished only when it survives real review.

---

END OF ENGINE


--- REGRA: quality/premium-polish.md ---

# VHX Framework

Version: 1.0.0

Module:
Quality

Engine:
Premium Polish

Status:
Production

---

# PURPOSE

Premium Polish is responsible for elevating a product from functional to refined.

A product can be correct and still feel unfinished.

A product can be usable and still feel basic.

A product can be visually attractive and still lack refinement.

Premium Polish exists to improve the small details that make an interface feel mature, trustworthy, intentional and professionally crafted.

Polish is not decoration.

Polish is controlled refinement.

---

# CORE PHILOSOPHY

Premium quality is created by details.

Details include:

Spacing precision

Typography rhythm

Visual hierarchy

Microinteractions

Empty states

Loading states

Error recovery

Button labels

Icon consistency

Surface depth

Color restraint

Responsive adaptation

Content clarity

Motion discipline

A premium interface does not scream.

It feels calm, confident and intentional.

---

# PRIMARY RESPONSIBILITY

Premium Polish controls:

• Final visual refinement

• Microcopy improvement

• Interaction feedback

• Empty state quality

• Loading state quality

• Error state quality

• Button and CTA clarity

• Visual hierarchy

• Component consistency

• Alignment precision

• Spacing refinement

• Typography refinement

• Icon refinement

• Motion refinement

• Mobile polish

• Accessibility preservation

• Anti-overdesign review

Premium Polish must respect all previous engines.

It must not change the product direction.

It improves execution quality.

---

# EXECUTION ORDER

Premium Polish runs after:

Identity Engine

↓

Design Engines

↓

Engineering Engines

↓

Product Engines

↓

Anti-AI Engine

↓

Premium Polish

Premium Polish must never be used to hide weak product thinking.

If the product is generic, return to Anti-AI Engine first.

If the layout is broken, return to Layout Engine first.

If the product does not solve a real workflow, return to Product Engine first.

Polish comes after structure.

---

# PREMIUM POLISH PIPELINE

Every product must follow this sequence.

STEP 01

Review product purpose

↓

STEP 02

Review visual hierarchy

↓

STEP 03

Review spacing rhythm

↓

STEP 04

Review typography rhythm

↓

STEP 05

Review color restraint

↓

STEP 06

Review component consistency

↓

STEP 07

Review interaction feedback

↓

STEP 08

Review microcopy

↓

STEP 09

Review states

↓

STEP 10

Review responsive polish

↓

STEP 11

Review motion

↓

STEP 12

Review accessibility preservation

↓

STEP 13

Remove overdesign

↓

STEP 14

Approve premium polish

---

# PREMIUM STANDARD

A polished product should feel:

Clear

Calm

Responsive

Consistent

Balanced

Trustworthy

Intentional

Easy to scan

Easy to use

Professional

It should not feel:

Overdecorated

Noisy

Generic

Heavy

Fragile

Inconsistent

Fake-premium

Premium does not mean more effects.

Premium means better decisions.

---

# VISUAL HIERARCHY POLISH

Visual hierarchy must make priority obvious.

Review:

What is the main action?

What is secondary?

What is informational?

What is decorative?

What needs user attention now?

What can stay quiet?

If everything has equal emphasis, nothing is important.

Premium interfaces guide the eye without forcing it.

---

# SPACING POLISH

Spacing must feel rhythmic.

Check:

Are related elements close?

Are unrelated elements separated?

Are sections breathing properly?

Are cards not too cramped?

Are forms not too loose?

Are dashboards dense enough?

Are landing pages spacious enough?

Spacing should support comprehension.

Do not use the same padding everywhere blindly.

Different components need different density.

---

# ALIGNMENT POLISH

Alignment creates professionalism.

Check:

Are edges aligned?

Are icons centered?

Are button labels visually centered?

Are form fields aligned?

Are cards equal when they should be?

Are tables aligned by data type?

Are sections using consistent container widths?

Small alignment errors make products feel amateur.

---

# TYPOGRAPHY POLISH

Typography must feel deliberate.

Check:

Is the heading hierarchy clear?

Is body text readable?

Are labels distinct from descriptions?

Are line heights comfortable?

Are long paragraphs broken?

Are numbers easy to scan?

Are font weights used sparingly?

Premium typography uses restraint.

Not every heading needs to be huge.

Not every important word needs to be bold.

---

# COPY POLISH

Copy must be specific, useful and human.

Improve:

Headlines

Subheadlines

Button labels

Empty states

Error messages

Success messages

Form helper text

Navigation labels

Tooltips

Modal confirmations

Remove:

Vague hype

Robotic language

Unnecessary adjectives

Generic placeholder text

Confusing labels

Microcopy is part of UX.

---

# CTA POLISH

CTA text must explain what happens next.

Bad:

Submit

Continue

Click here

Get started

Good:

Create account

Save customer

Generate report

Book a demo

Add first product

Send proposal

Premium CTAs reduce uncertainty.

---

# BUTTON POLISH

Buttons must feel consistent.

Review:

Height

Padding

Radius

Icon size

Icon position

Loading behavior

Disabled state

Hover state

Focus state

Label clarity

Button hierarchy should be clear:

Primary

Secondary

Tertiary

Danger

Ghost

Icon-only

Do not create new button styles for every section.

---

# FORM POLISH

Forms must feel safe and easy.

Review:

Labels

Helper text

Placeholder usage

Validation timing

Error placement

Focus style

Input height

Required fields

Disabled fields

Success feedback

Do not make forms visually impressive but hard to complete.

A premium form feels calm and predictable.

---

# ERROR MESSAGE POLISH

Error messages should explain recovery.

Bad:

Error.

Invalid.

Something went wrong.

Good:

Enter a valid email address.

We could not save your changes. Check your connection and try again.

This customer already exists. Open existing record or review duplicate details.

Error copy must be specific.

Do not expose raw technical errors to users.

---

# EMPTY STATE POLISH

Empty states must guide action.

A polished empty state includes:

What is missing

Why it matters

What to do next

Optional example

Primary action

Bad:

No data.

Good:

No leads yet. Add your first lead or import a spreadsheet to start building your sales pipeline.

Empty states are onboarding moments.

---

# LOADING STATE POLISH

Loading states must preserve confidence.

Use:

Skeletons for structured content

Button loading for actions

Inline loading for small updates

Progress for long tasks

Task-specific messages for AI

Avoid:

Blank screens

Infinite spinner without context

Layout jumps

Loading that blocks unrelated work

Loading should feel controlled.

---

# SUCCESS STATE POLISH

Success states should confirm completion.

Good success messages:

Customer saved.

Report generated.

Task completed.

Invite sent.

Product added to cart.

Rules:

Be specific.

Do not over-celebrate routine actions.

Use stronger celebration only for meaningful milestones.

A premium product confirms without being annoying.

---

# MICROINTERACTION POLISH

Microinteractions improve feedback.

Examples:

Button hover

Button active press

Input focus

Menu open

Toast entrance

Modal transition

Tab change

Checkbox selection

Drag state

Rules:

Keep microinteractions subtle.

Make feedback immediate.

Use motion only where it clarifies interaction.

Do not animate everything.

---

# MOTION POLISH

Motion should feel natural and fast.

Good motion:

Short duration

Clear easing

Purposeful transition

No delay on critical actions

Reduced motion support

Bad motion:

Slow fade-ins everywhere

Bouncy dashboard cards

Infinite decorative animations

Motion that delays reading

Motion should improve clarity, not steal attention.

---

# COLOR POLISH

Color must be controlled.

Review:

Are semantic colors used correctly?

Is primary color overused?

Are danger and success colors reserved for meaning?

Is contrast strong?

Are muted colors readable?

Are backgrounds not too busy?

Are gradients justified?

Premium color systems are restrained.

Color should guide decisions.

---

# SURFACE POLISH

Surfaces define depth.

Review:

Background

Cards

Panels

Modals

Dropdowns

Tables

Sidebars

Headers

Rules:

Use subtle surface differences.

Avoid too many shadows.

Use borders when shadow is unnecessary.

Do not make every card float.

Depth should communicate layering.

---

# SHADOW POLISH

Shadows should be subtle.

Use shadows for:

Overlays

Dropdowns

Modals

Floating actions

Important cards when justified

Avoid:

Heavy shadows everywhere

Colored glows by default

Stacked shadows without reason

Shadow is hierarchy, not decoration.

---

# BORDER POLISH

Borders can create clean structure.

Use borders for:

Inputs

Cards

Tables

Separators

Panels

Subtle grouping

Rules:

Keep borders low contrast but visible.

Do not put borders around every element.

Use spacing before adding more lines.

Borders should reduce confusion, not increase noise.

---

# RADIUS POLISH

Radius must match product identity.

Review:

Are all radii consistent?

Are cards, inputs and buttons visually related?

Is rounded-full overused?

Does the product feel too childish or too rigid?

Premium radius feels intentional.

Do not use random radius values.

---

# ICON POLISH

Icons must be consistent.

Review:

Same icon style

Same stroke weight

Same size scale

Correct alignment

Meaningful usage

Accessible labels for icon buttons

Avoid:

Random icons

Decorative icons everywhere

Mismatched filled and outlined icons

Icons that do not match text

Icons should support scanning.

---

# TABLE POLISH

Tables must be readable and efficient.

Review:

Header contrast

Column alignment

Row spacing

Status badges

Actions placement

Hover state

Empty state

Pagination

Responsive behavior

Numbers should align consistently.

Dates should be formatted clearly.

Actions should be predictable.

Tables are premium when they are easy to scan.

---

# DASHBOARD POLISH

Dashboards need restraint.

Improve:

Metric labels

Comparison context

Time range visibility

Alert clarity

Filter layout

Table density

Chart readability

Loading skeletons

Empty states

Remove:

Decorative cards

Fake gradients

Unnecessary icons

Oversized spacing

A premium dashboard helps users work faster.

---

# LANDING PAGE POLISH

Landing pages need persuasive rhythm.

Improve:

Hero specificity

CTA visibility

Section transitions

Trust signals

Feature clarity

Objection handling

FAQ usefulness

Social preview

Mobile hero

Remove:

Generic hype

Fake proof

Random abstract visuals

Too many animations

A polished landing page converts through clarity.

---

# SAAS POLISH

SaaS products need continuity.

Improve:

Onboarding

First action

Empty states

Navigation labels

Settings organization

Upgrade prompts

Billing clarity

Dashboard usefulness

Support access

A premium SaaS product feels ready for repeated use.

---

# E-COMMERCE POLISH

E-commerce needs purchase confidence.

Improve:

Product images

Price clarity

Variant selection

Cart feedback

Checkout errors

Shipping explanation

Return information

Order confirmation

Mobile checkout

A premium store removes buying anxiety.

---

# CRM POLISH

CRM products need action clarity.

Improve:

Today’s follow-ups

Lead status

Pipeline cards

Customer timeline

Task priority

Search

Filters

Duplicate warnings

Mobile quick actions

A premium CRM helps users know who to contact next.

---

# AI PRODUCT POLISH

AI products need trust and control.

Improve:

Input guidance

Prompt examples

Output formatting

Regenerate controls

Edit flow

Source visibility

Loading messages

Error recovery

Privacy explanation

Remove:

"Ask anything" without context

Fake confidence

Glowing AI decoration

AI output that cannot be reused

A premium AI product makes uncertainty manageable.

---

# RESPONSIVE POLISH

Responsive polish is mandatory.

Check mobile:

Is the main action visible?

Is text readable?

Are tap targets comfortable?

Does navigation work?

Are cards stacked logically?

Do tables work?

Do forms fit?

Is horizontal overflow gone?

Mobile polish is not optional.

---

# TOUCH POLISH

Touch interfaces need space.

Review:

Button size

Icon button hit area

Spacing between actions

Swipe gestures only when obvious

Avoid tiny controls

Avoid hover-only interactions

Touch users should not struggle to tap.

---

# ACCESSIBILITY POLISH

Premium polish must preserve accessibility.

Do not improve visuals by reducing usability.

Check:

Contrast

Focus state

Keyboard flow

Labels

ARIA only when needed

Reduced motion

Semantic HTML

Screen reader clarity

Accessibility is not separate from polish.

It is part of polish.

---

# PERFORMANCE POLISH

Polish must not make the product heavy.

Reject:

Huge background videos

Excessive blur

Too many animations

Heavy shadows everywhere

Unoptimized images

Large icon imports

Unused libraries

Premium performance feels smooth and instant.

A slow premium interface is not premium.

---

# CONTENT REALISM POLISH

Final content must feel real.

Replace:

Lorem ipsum

Feature 1

John Doe

Company Name

Random numbers

Perfect charts

With:

Realistic sample names

Product-specific labels

Useful examples

Mixed data states

Realistic values

Realistic content improves credibility.

---

# DETAIL LAYERING

Premium products include small helpful details.

Examples:

Last updated timestamp

Saved automatically message

Clear time range

Filter count

Applied filters

Unsaved changes warning

Keyboard shortcut hint

Optional helper text

Contextual tooltip

But details must not overload the interface.

Add detail where it reduces doubt.

---

# REDUCTION POLISH

Polish often means removing things.

Remove:

Extra icons

Extra borders

Extra shadows

Extra sections

Extra words

Extra colors

Extra animations

Extra cards

Extra CTAs

A premium product is not full of everything.

It is edited.

---

# ANTI-OVERDESIGN RULE

If an element exists only to make the interface look impressive, remove it.

If a visual effect does not improve clarity, trust, hierarchy or action, remove it.

If decoration competes with content, remove it.

Premium design is disciplined.

---

# PREMIUM POLISH DECISION RULES

RULE-0001

IF

Everything has equal emphasis

THEN

Rebuild visual hierarchy

Reason:

Users need priority.

---

RULE-0002

IF

Spacing feels random

THEN

Normalize spacing using system scale

Reason:

Rhythm creates professionalism.

---

RULE-0003

IF

Copy is vague

THEN

Rewrite with specific action and context

Reason:

Specific copy increases trust.

---

RULE-0004

IF

State feedback is missing

THEN

Add loading, success, error, empty or disabled state

Reason:

Premium products handle reality.

---

RULE-0005

IF

Microinteraction slows user action

THEN

Simplify or remove it

Reason:

Feedback must not reduce speed.

---

RULE-0006

IF

Visual effect hurts performance

THEN

Remove or replace it

Reason:

Premium products feel fast.

---

RULE-0007

IF

Mobile layout feels squeezed

THEN

Redesign mobile hierarchy

Reason:

Mobile needs its own polish.

---

RULE-0008

IF

Form causes uncertainty

THEN

Add labels, helper text, validation and clearer feedback

Reason:

Forms must feel safe.

---

RULE-0009

IF

Dashboard looks decorative

THEN

Improve data hierarchy and remove visual noise

Reason:

Dashboards are tools.

---

RULE-0010

IF

AI output is hard to reuse

THEN

Add edit, copy, save or export options

Reason:

AI output must become useful work.

---

RULE-0011

IF

Store checkout creates doubt

THEN

Clarify cost, shipping, payment and recovery

Reason:

Trust drives purchase completion.

---

RULE-0012

IF

Polish reduces accessibility

THEN

Reject polish

Reason:

Accessibility is quality.

---

# PREMIUM POLISH ANTI-PATTERNS

Never add effects just to look premium.

Never use heavy animation everywhere.

Never use shadows as decoration.

Never make text less readable for aesthetics.

Never remove focus outlines for visual cleanliness.

Never make mobile secondary.

Never rely on fake proof.

Never polish generic copy instead of rewriting it.

Never make every component oversized.

Never hide important actions.

Never sacrifice performance for visual drama.

Never confuse luxury with usability.

---

# QUALITY GATE

Before approving Premium Polish, verify:

Is hierarchy clear?

Is spacing rhythmic?

Is alignment precise?

Is typography readable?

Is copy specific?

Are CTAs clear?

Are states polished?

Are forms safe and clear?

Are errors recoverable?

Are loading states stable?

Are empty states useful?

Are icons consistent?

Are colors restrained?

Are shadows subtle?

Is motion purposeful?

Is mobile experience refined?

Is accessibility preserved?

Is performance protected?

Was unnecessary decoration removed?

Does the product feel intentionally crafted?

If any answer is negative,

refine before final review.

---

# OUTPUT

Premium Polish must produce:

Hierarchy Refinement

↓

Spacing and Alignment Refinement

↓

Typography Refinement

↓

Copy and Microcopy Refinement

↓

Component State Refinement

↓

Interaction Feedback Refinement

↓

Visual Restraint Review

↓

Responsive Polish Review

↓

Accessibility Preservation Review

↓

Performance Preservation Review

↓

Overdesign Removal Plan

↓

Approved Premium Polish Model

Only after this output is approved may the product proceed to consistency and final review.

---

END OF ENGINE


--- REGRA: docs/ROADMAP.md ---

# VHX Framework


Version: 1.0.0

Document:
Roadmap

Status:
Production

---

# PURPOSE

This document defines the official roadmap for the VHX Framework.

The roadmap exists to guide the evolution of the framework without losing consistency, quality, identity or purpose.

The VHX Framework must grow carefully.

New engines, templates, examples, recipes and checklists may be added only when they improve the framework.

Growth must never make the system confusing.

Growth must never weaken the anti-generic standard.

Growth must never turn VHX into a random collection of prompts.

---

# ROADMAP PHILOSOPHY

The VHX Framework must evolve like a product.

Not like a folder full of notes.

Every new addition must have:

Clear purpose

Defined responsibility

Compatibility with existing engines

Quality rules

Review criteria

Reason to exist

No module should be added only because it sounds useful.

No module should duplicate another module.

No module should reduce the quality standard.

---

# CURRENT VERSION

Current version:

1.0.0

Version 1.0.0 is the foundation release.

It defines the complete base system for creating high-quality, non-generic, product-aware interfaces with AI assistance.

This version focuses on:

Core reasoning

Design direction

Engineering standards

Product patterns

Quality gates

Anti-AI review

Final approval

Version 1.0.0 is designed to be stable enough for real project usage.

---

# VERSION 1.0.0 SCOPE

Version 1.0.0 includes the following official areas:

Core

Design

Engineering

Product

Quality

Docs

Knowledge base structure

Version 1.0.0 does not try to solve every possible product type.

It focuses on the most common and useful product categories for front-end, SaaS, dashboards, landing pages, CRMs, e-commerce, portfolios and AI products.

---

# COMPLETED FOUNDATION MODULES

The following module groups are part of the VHX 1.0.0 foundation.

---

## CORE MODULES

Core modules define how the framework thinks.

Included:

identity-engine.md

context-engine.md

decision-engine.md

planning-engine.md

review-engine.md

Core modules control:

Product identity

Context understanding

Decision logic

Planning

Review discipline

No design or code should be generated before the Core layer is respected.

---

## DESIGN MODULES

Design modules define how the framework creates visual and experiential quality.

Included:

ui-engine.md

ux-engine.md

layout-engine.md

typography-engine.md

color-engine.md

motion-engine.md

iconography-engine.md

accessibility-engine.md

Design modules control:

Interface structure

User experience

Layout logic

Typography

Color meaning

Motion

Icons

Accessibility

The design layer exists to prevent random visual generation.

---

## ENGINEERING MODULES

Engineering modules define how the framework generates maintainable front-end implementation.

Included:

react-engine.md

next-engine.md

html-engine.md

css-engine.md

tailwind-engine.md

performance-engine.md

seo-engine.md

testing-engine.md

Engineering modules control:

React architecture

Next.js structure

Semantic HTML

CSS strategy

Tailwind discipline

Performance

SEO

Testing

The engineering layer exists to prevent fragile demo code.

---

## PRODUCT MODULES

Product modules define category-specific rules.

Included:

landing-engine.md

dashboard-engine.md

saas-engine.md

ecommerce-engine.md

portfolio-engine.md

crm-engine.md

ai-product-engine.md

Product modules control:

Landing pages

Dashboards

SaaS systems

E-commerce stores

Portfolios

CRM systems

AI products

The product layer exists to prevent generic interfaces that ignore category expectations.

---

## QUALITY MODULES

Quality modules define final review and approval.

Included:

anti-ai-engine.md

premium-polish.md

consistency-engine.md

design-audit.md

final-review.md

Quality modules control:

Anti-generic review

Premium polish

Consistency

Design audit

Final approval

The quality layer exists to prevent unfinished or AI-looking products from being approved.

---

## DOCS

Docs define global rules and evolution.

Included:

VDR-RULES.md

ROADMAP.md

Docs control:

Framework rules

Roadmap

Governance

Approval standards

Evolution criteria

---

# ROADMAP PRINCIPLES

Every future version must follow these principles.

---

## PRINCIPLE 01 — DO NOT BREAK THE FOUNDATION

Future changes must not weaken version 1.0.0.

Any new feature must respect:

Core reasoning

Design system

Engineering discipline

Product specificity

Quality gates

Anti-AI review

Final review

If a new addition conflicts with the foundation, the foundation wins.

---

## PRINCIPLE 02 — QUALITY OVER QUANTITY

More modules do not automatically make the framework better.

A smaller framework with strong rules is better than a large framework with weak direction.

New modules must solve real gaps.

Do not add modules only to make the framework look larger.

---

## PRINCIPLE 03 — NO DUPLICATE RESPONSIBILITIES

Each engine must have a clear responsibility.

If a new idea already belongs to an existing engine, improve the existing engine instead of creating a new one.

Duplicate modules create confusion.

Confusion creates inconsistent output.

---

## PRINCIPLE 04 — PRODUCT REALISM FIRST

The framework must always prioritize realistic products.

Every future feature should improve at least one of these:

Real workflows

Real user states

Realistic mock data

Specific copy

Useful interactions

Maintainable code

Accessibility

Performance

Trust

If it only improves visual decoration, it must be carefully reviewed.

---

## PRINCIPLE 05 — ANTI-AI STANDARD MUST GET STRONGER

The framework exists partly to avoid generic AI-generated interfaces.

Future versions must improve anti-generic detection.

They must not introduce more AI clichés.

Any new visual pattern, template or recipe must be reviewed for generic AI signals.

---

# RELEASE STRATEGY

The VHX Framework uses semantic versioning.

Format:

MAJOR.MINOR.PATCH

Example:

1.0.0

1.1.0

1.1.1

2.0.0

---

# VERSION MEANING

MAJOR version:

Used when the framework structure changes significantly.

Example:

2.0.0

---

MINOR version:

Used when new modules, templates, recipes or important capabilities are added without breaking the foundation.

Example:

1.1.0

---

PATCH version:

Used for corrections, refinements, wording improvements or small rule updates.

Example:

1.0.1

---

# RELEASE REQUIREMENTS

A new release may happen only when:

Changes are documented.

Affected modules are reviewed.

No contradictions are introduced.

VDR rules are respected.

Final Review logic still works.

Anti-AI quality is preserved.

The version number is updated.

The changelog is updated.

---

# VERSION 1.0.0 GOALS

Version 1.0.0 goals:

Create complete base framework.

Define all major engines.

Define product category standards.

Define quality gates.

Prevent generic AI design.

Support front-end generation.

Support Antigravity-style project creation.

Support reusable project rules.

Support scalable evolution.

Version 1.0.0 is considered successful when it can guide full project generation from idea to review.

---

# VERSION 1.0.1 ROADMAP

Type:

Patch release

Goal:

Improve clarity and fix wording.

Possible changes:

Fix typos.

Improve examples.

Clarify rules.

Remove duplicated statements.

Improve module readability.

Improve file formatting.

Add missing cross-references.

Strengthen quality gates without changing structure.

Version 1.0.1 should not add major new modules.

---

# VERSION 1.1.0 ROADMAP

Type:

Minor release

Goal:

Expand practical usage through templates, examples and checklists.

Possible additions inside existing knowledge folders:

Project starter templates

Landing page checklist

Dashboard checklist

SaaS checklist

CRM checklist

AI product checklist

Component checklist

Final review checklist

Before/after examples

Anti-AI examples

Realistic mock data examples

Version 1.1.0 should make the framework easier to apply in real projects.

---

# VERSION 1.2.0 ROADMAP

Type:

Minor release

Goal:

Improve product-specific coverage.

Possible additions:

Admin Panel guidelines

Documentation site guidelines

Marketplace guidelines

Course platform guidelines

Mobile-first web app guidelines

Local business website guidelines

Internal tool guidelines

B2B SaaS guidelines

Student project guidelines

Version 1.2.0 should be added only if these product types are actually needed.

Do not add product types without strong reason.

---

# VERSION 1.3.0 ROADMAP

Type:

Minor release

Goal:

Improve design system maturity.

Possible additions:

Component variant recipes

Button system recipe

Form system recipe

Table system recipe

Modal system recipe

Navigation system recipe

Status badge system recipe

Dark mode recipe

Theme recipe

Token naming recipe

Version 1.3.0 should help create more consistent UI systems.

---

# VERSION 1.4.0 ROADMAP

Type:

Minor release

Goal:

Improve engineering workflows.

Possible additions:

Project structure recipe

React component recipe

Next.js app router recipe

Tailwind config recipe

State management guideline

API integration guideline

Form validation guideline

Error boundary guideline

Testing setup checklist

Version 1.4.0 should improve implementation reliability.

---

# VERSION 1.5.0 ROADMAP

Type:

Minor release

Goal:

Improve AI-assisted project generation.

Possible additions:

Prompting recipes

Antigravity workflow guide

AI project review checklist

AI code correction checklist

AI design correction checklist

AI-generated bug detection checklist

Prompt-to-product workflow

Context package template

Version 1.5.0 should make the framework easier to use with AI coding tools.

---

# VERSION 2.0.0 ROADMAP

Type:

Major release

Goal:

Introduce mature framework governance and expanded architecture.

Possible changes:

Formal module dependency map

Module scoring system

Automated review checklist format

Expanded design system documentation

Project-type playbooks

More advanced quality scoring

Reusable command structure

Framework configuration file

Stronger framework onboarding guide

Version 2.0.0 should only happen when version 1.x proves stable.

Do not rush major version changes.

---

# KNOWLEDGE BASE ROADMAP

The knowledge folder is reserved for practical reusable materials.

Existing structure:

knowledge/examples/

knowledge/templates/

knowledge/recipes/

knowledge/checklists/

These folders should be filled carefully.

They must support the engines.

They must not replace the engines.

---

# EXAMPLES ROADMAP

The examples folder may include before/after examples.

Possible examples:

Generic landing page vs VHX landing page

Generic dashboard vs VHX dashboard

Bad AI product vs VHX AI product

Weak CRM vs VHX CRM

Generic portfolio vs VHX portfolio

Bad Tailwind component vs VHX component

Examples should show:

Problem

Why it fails

Corrected version

Reasoning

Related engine

Examples must teach the framework standard.

---

# TEMPLATES ROADMAP

The templates folder may include reusable project templates.

Possible templates:

Landing page structure template

Dashboard structure template

SaaS app structure template

CRM app structure template

E-commerce page template

Portfolio case study template

AI product workflow template

Final review report template

Templates must be flexible.

Templates must not become generic patterns.

A template must guide thinking, not force sameness.

---

# RECIPES ROADMAP

The recipes folder may include practical step-by-step instructions.

Possible recipes:

How to create a hero section

How to design a useful dashboard

How to create realistic mock data

How to avoid generic AI copy

How to structure a CRM pipeline

How to design loading states

How to design empty states

How to create accessible forms

How to polish a Tailwind interface

Recipes should be practical and action-oriented.

---

# CHECKLISTS ROADMAP

The checklists folder may include fast review tools.

Possible checklists:

Landing page checklist

Dashboard checklist

SaaS checklist

CRM checklist

E-commerce checklist

Portfolio checklist

AI product checklist

Accessibility checklist

Performance checklist

Anti-AI checklist

Final review checklist

Checklists should help review quickly without replacing deep engine rules.

---

# MODULE ADDITION RULES

A new module may be added only when it passes all criteria.

Criteria:

It solves a real recurring problem.

It has a clear responsibility.

It does not duplicate another module.

It has decision rules.

It has anti-patterns.

It has a quality gate.

It connects to existing engines.

It improves product quality.

It does not make the framework harder to use.

If any criterion fails, do not add the module.

---

# MODULE UPDATE RULES

Existing modules may be updated when:

Rules are unclear.

Examples are weak.

New recurring problems appear.

Better standards are discovered.

A product type exposes a gap.

The update improves reliability.

Do not update modules randomly.

Every update must have a reason.

---

# DEPRECATION RULES

A rule, module or pattern may be deprecated when:

It is redundant.

It conflicts with stronger rules.

It causes confusion.

It creates generic output.

It is replaced by a better pattern.

It no longer matches framework goals.

Deprecated content should be documented before removal.

Do not silently remove important standards.

---

# CHANGELOG REQUIREMENT

Every meaningful change must be recorded in CHANGELOG.md.

A changelog entry should include:

Version

Date

Added

Changed

Fixed

Removed

Reason when useful

The changelog keeps the framework trustworthy.

---

# GOVERNANCE RULES

The framework must be governed by quality.

Not by speed.

Not by trend.

Not by visual hype.

Not by adding every possible idea.

Governance must protect:

Clarity

Consistency

Specificity

Accessibility

Performance

Maintainability

Anti-AI quality

Final review honesty

---

# REVIEW BEFORE RELEASE

Before any new release, verify:

Does this change improve the framework?

Does it respect VDR rules?

Does it duplicate another module?

Does it make usage clearer?

Does it preserve anti-AI quality?

Does it preserve accessibility?

Does it preserve maintainability?

Does it need documentation?

Does the version number need update?

Does CHANGELOG.md need update?

No release should happen without review.

---

# ACCEPTANCE CRITERIA FOR FUTURE VERSIONS

A future version is acceptable only if:

It improves real project output.

It reduces generic AI patterns.

It improves design or engineering quality.

It remains understandable.

It keeps modules organized.

It respects the existing structure.

It does not introduce contradictions.

It strengthens final review.

It helps a real user build better projects.

If a version only adds size, it should not be released.

---

# ROADMAP LIMITS

The roadmap is directional.

It is not a promise to add everything.

Some planned items may be removed.

Some items may be delayed.

Some items may be merged.

Some may be rejected after testing.

The roadmap must adapt to real usage.

The framework should evolve based on quality needs, not assumptions.

---

# CURRENT PRIORITIES AFTER 1.0.0

The recommended next priorities are:

1. Finalize top-level documentation.
2. Create README.md.
3. Create FRAMEWORK.md.
4. Create CHANGELOG.md.
5. Create LICENSE.md.
6. Add practical checklists.
7. Add examples of bad vs good outputs.
8. Add templates for common project types.
9. Add recipes for repeated workflows.
10. Test the framework on real projects.

Do not expand too fast before testing the foundation.

---

# TESTING THE FRAMEWORK

The framework should be tested on real project prompts.

Suggested test projects:

Landing page for local business

Dashboard for sales tracking

CRM for small sales team

Portfolio for ADS student

E-commerce product page

AI study assistant

Agriculture ERP dashboard

SaaS pricing page

Each test should verify:

Does VHX prevent generic output?

Does it improve specificity?

Does it produce better UI?

Does it produce better UX?

Does it improve code quality?

Does it catch missing states?

Does it improve final review?

---

# SUCCESS METRICS

The framework is successful when generated products:

Feel specific.

Avoid AI clichés.

Use realistic data.

Have clear workflows.

Handle states.

Work on mobile.

Respect accessibility.

Load reasonably fast.

Use consistent components.

Have better copy.

Feel like real products.

Can be continued by a developer.

Pass Final Review honestly.

---

# FAILURE SIGNALS

The framework needs improvement if products still show:

Generic hero sections

Purple-blue gradient defaults

Three vague cards

Fake testimonials

Fake dashboards

No loading states

No error states

Weak mobile

Poor accessibility

Random styling

Unclear workflow

Unmaintainable code

If these patterns appear repeatedly, update the relevant engines.

---

# ROADMAP DECISION RULES

RULE-0001

IF

A proposed addition does not improve project quality

THEN

Do not add it

Reason:

The framework must stay focused.

---

RULE-0002

IF

A new module duplicates an existing module

THEN

Improve the existing module instead

Reason:

Duplicate responsibility creates confusion.

---

RULE-0003

IF

A new template creates generic output

THEN

Reject or redesign it

Reason:

Templates must not weaken anti-AI quality.

---

RULE-0004

IF

A future feature makes the framework harder to use

THEN

Simplify before release

Reason:

Framework usability matters.

---

RULE-0005

IF

A rule conflicts with accessibility

THEN

Accessibility wins

Reason:

Accessibility is mandatory.

---

RULE-0006

IF

A rule conflicts with user clarity

THEN

User clarity wins

Reason:

The framework exists to support users.

---

RULE-0007

IF

A planned feature is not tested in real use

THEN

Keep it experimental

Reason:

Stable releases require confidence.

---

RULE-0008

IF

A recurring failure appears in generated projects

THEN

Update the relevant engine or checklist

Reason:

Roadmap should respond to real problems.

---

RULE-0009

IF

A release changes standards

THEN

Update documentation and changelog

Reason:

Framework evolution must be traceable.

---

RULE-0010

IF

The framework grows too large

THEN

Prioritize consolidation over expansion

Reason:

A clear framework is stronger than a bloated one.

---

# ROADMAP QUALITY GATE

Before approving the roadmap or any roadmap update, verify:

Does it preserve the framework purpose?

Does it avoid unnecessary expansion?

Does it strengthen real project output?

Does it protect anti-AI quality?

Does it protect accessibility?

Does it protect performance?

Does it protect consistency?

Does it protect maintainability?

Does it respect existing structure?

Does it define clear next priorities?

If any answer is negative,

revise the roadmap.

---

# OUTPUT

The Roadmap must produce:

Current Version Definition

↓

Completed Foundation Scope

↓

Future Version Direction

↓

Knowledge Base Expansion Plan

↓

Module Addition Rules

↓

Module Update Rules

↓

Release Governance

↓

Testing Strategy

↓

Success Metrics

↓

Failure Signals

↓

Roadmap Decision Rules

↓

Approved Evolution Plan

---

# END CONDITION

The roadmap is valid when it helps the framework evolve without losing quality.

The VHX Framework must grow only when growth improves real output.

A smaller, sharper framework is better than a larger, weaker one.

The roadmap must protect the purpose of VHX:

Create specific, useful, accessible, performant, polished and non-generic products with AI assistance.

---

END OF DOCUMENT


--- REGRA: docs/VDR-RULES.md ---

# VHX Framework

Version: 1.0.0

Document:
VDR Rules

Status:
Production

---

# VDR MEANING

VDR means:

VHX Design Rules

The VDR system is the official rule layer of the VHX Framework.

It defines the mandatory principles, restrictions, review criteria and decision rules that every project must follow.

The VDR exists to prevent random decisions.

The VDR exists to force consistency.

The VDR exists to make AI-generated interfaces feel intentional, specific, professional and production-ready.

---

# PURPOSE

The purpose of this document is to define the universal rules that apply across the entire VHX Framework.

These rules apply to:

Core engines

Design engines

Engineering engines

Product engines

Quality engines

Documentation

Templates

Recipes

Checklists

Generated interfaces

Generated code

Generated copy

Generated design systems

No engine may ignore the VDR.

No project may be approved if it violates critical VDR rules.

---

# CORE PRINCIPLE

The VHX Framework must never generate a product by decoration first.

Every product must begin with:

User

Context

Goal

Product type

Workflow

Identity

Constraints

Only after that should design and code decisions be made.

A product that starts with visual style before understanding the problem is not VHX-compliant.

---

# RULE PRIORITY ORDER

When rules conflict, follow this priority order:

1. User safety
2. Accessibility
3. Real user goal
4. Product clarity
5. Functional correctness
6. Responsiveness
7. Performance
8. Maintainability
9. Visual consistency
10. Premium polish
11. Decorative style

Decoration always has the lowest priority.

A beautiful interface that harms usability must be rejected.

---

# UNIVERSAL RULES

The following rules apply to every project.

---

## VDR-0001 — PURPOSE BEFORE STYLE

Every product must define its purpose before visual design.

The system must answer:

What is this?

Who is it for?

What problem does it solve?

What action should the user take?

Why does this product exist?

If the purpose is unclear, do not design the interface yet.

---

## VDR-0002 — CONTEXT BEFORE COMPONENTS

Do not generate components before understanding context.

A button, card, table or dashboard widget must exist because the product needs it.

Components must not be added only because templates usually include them.

Every component must have a job.

---

## VDR-0003 — USER GOAL BEFORE BUSINESS HYPE

The interface must support what the user is trying to do.

Business goals matter, but the user goal must be clear.

Do not use marketing language to hide a weak workflow.

A user should always understand:

Where they are.

What they can do.

What happens next.

---

## VDR-0004 — SPECIFICITY OVER GENERIC COPY

Generic copy is not allowed as final content.

Reject phrases like:

Transform your workflow

Unlock your potential

Powerful platform

Next-generation solution

Seamless experience

AI-powered productivity

Revolutionize your business

Copy must be specific to the user, product and result.

---

## VDR-0005 — REAL WORKFLOW REQUIRED

Every product must support a real workflow.

A workflow must include:

Start point

User input

Action

System response

Success state

Failure state

Next step

If a product only shows static sections without supporting action, it is incomplete.

---

## VDR-0006 — NO FAKE PROOF

Never invent:

Testimonials

Ratings

Reviews

User counts

Client logos

Awards

Revenue numbers

Growth metrics

Security badges

Case studies

If real proof does not exist, use honest trust signals instead.

---

## VDR-0007 — REALISTIC MOCK DATA

Mock data must be realistic.

Do not use perfect charts, fake huge growth or random meaningless numbers.

Use realistic:

Names

Dates

Statuses

Currency

Phone numbers

Tasks

Orders

Leads

Products

Activities

Errors

Realistic data reveals whether the product can handle real usage.

---

## VDR-0008 — STATES ARE REQUIRED

Every important component or flow must define relevant states.

Required states may include:

Default

Hover

Focus

Active

Disabled

Loading

Empty

Error

Success

Selected

Permission denied

No results

Validation error

A product with only the perfect state is not production-ready.

---

## VDR-0009 — ACCESSIBILITY IS NOT OPTIONAL

Accessibility is a required quality standard.

Every product must include:

Semantic structure

Keyboard usability

Visible focus states

Readable contrast

Form labels

Accessible buttons

Alt text strategy

Reduced motion support when motion exists

Accessibility failure in a core flow blocks approval.

---

## VDR-0010 — MOBILE IS REQUIRED

Every product must work on mobile unless explicitly scoped otherwise.

Mobile must have:

Readable text

Comfortable touch targets

No horizontal overflow

Usable navigation

Visible primary action

Usable forms

Adapted layout

Mobile is not an afterthought.

---

# DESIGN RULES

---

## VDR-0101 — DESIGN TOKENS REQUIRED

Medium and large projects must use design tokens.

Tokens should define:

Colors

Typography

Spacing

Radius

Shadows

Borders

Motion

Z-index

Breakpoints

Random values are not allowed when a token should exist.

---

## VDR-0102 — COLOR MUST HAVE MEANING

Colors must be semantic and intentional.

Primary color:

Main action and brand emphasis.

Danger color:

Error or destructive action.

Success color:

Positive result or completed status.

Warning color:

Risk or attention.

Muted color:

Secondary information.

Do not use semantic colors decoratively.

---

## VDR-0103 — TYPOGRAPHY MUST CREATE HIERARCHY

Typography must help users scan and understand.

Headings must be specific.

Body text must be readable.

Labels must be clear.

Numbers must be easy to compare.

Do not use random font sizes or weights.

Do not make everything bold.

---

## VDR-0104 — SPACING MUST FOLLOW A SYSTEM

Spacing must show relationship.

Related items should be close.

Unrelated sections should have separation.

Internal padding must be consistent.

Do not invent random spacing values.

Do not use the same padding everywhere without context.

---

## VDR-0105 — LAYOUT MUST SUPPORT TASKS

Layout is not decoration.

Layout must support:

Reading

Scanning

Comparing

Acting

Recovering

Navigating

If the layout looks good but slows the user down, it fails.

---

## VDR-0106 — VISUAL HIERARCHY REQUIRED

Every screen must make priority obvious.

The user must know:

What matters most.

What action is primary.

What is secondary.

What is informational.

What is dangerous.

Flat hierarchy is a design failure.

---

## VDR-0107 — COMPONENT CONSISTENCY REQUIRED

Reusable components must remain consistent.

Buttons, inputs, cards, badges, tables, modals, alerts and navigation must follow a shared system.

Do not create a new visual style for each section.

---

## VDR-0108 — DECORATION MUST HAVE PURPOSE

Visual effects are allowed only when they improve:

Clarity

Trust

Hierarchy

Brand identity

Feedback

Comprehension

Do not add gradients, glows, shadows, glassmorphism or animations only to look modern.

---

## VDR-0109 — NO DEFAULT AI VISUAL CLICHÉS

Reject default AI visual patterns:

Purple-blue gradient hero

Glowing orb

Sparkle icons everywhere

Glass cards everywhere

Floating abstract blobs

Three identical feature cards

Fake dashboard mockup

Generic dark futuristic UI

These may only be used if justified by identity and context.

---

## VDR-0110 — DESIGN MUST MATCH PRODUCT CATEGORY

Different products need different design density.

Landing page:

More persuasion and rhythm.

Dashboard:

More clarity and data density.

CRM:

Fast scanning and follow-up actions.

E-commerce:

Product confidence and checkout clarity.

AI product:

Input, output, review and trust.

Portfolio:

Proof, process and personality.

Design must match category expectations.

---

# ENGINEERING RULES

---

## VDR-0201 — SEMANTIC HTML REQUIRED

Use semantic HTML whenever possible.

Use:

header

nav

main

section

article

aside

footer

button

a

form

label

table

Do not build everything with divs.

Semantic structure improves accessibility, SEO and maintainability.

---

## VDR-0202 — CSS MUST BE SYSTEMATIC

CSS must use consistent values, naming and organization.

Avoid:

Random hex colors

Random spacing

Deep selectors

!important

Duplicated blocks

One-off component styles

CSS should express a design system.

---

## VDR-0203 — TAILWIND MUST NOT BECOME CHAOS

Tailwind utilities must be intentional.

Avoid:

Arbitrary values everywhere

Huge duplicated class strings

Gradient defaults

Rounded everything

Shadow-heavy cards

No focus states

No component extraction

Repeated patterns must become components or variants.

---

## VDR-0204 — REACT COMPONENTS MUST HAVE RESPONSIBILITY

React components must be focused.

Avoid:

Huge components

Mixed business logic and UI

Unclear prop names

Repeated JSX

Unnecessary state

Unnecessary effects

Every component must have a clear role.

---

## VDR-0205 — NEXT.JS SERVER/CLIENT BOUNDARY MUST BE INTENTIONAL

Do not use client components everywhere by default.

Use client components only when needed for:

State

Effects

Browser APIs

User interaction

Client-only libraries

Keep server-rendered content server-side when possible.

---

## VDR-0206 — PERFORMANCE IS REQUIRED

Every product must avoid unnecessary weight.

Control:

Images

Fonts

JavaScript

Libraries

Animations

Third-party scripts

Charts

Large lists

A slow product feels broken.

---

## VDR-0207 — LOADING MUST BE DESIGNED

Do not show blank screens for important content.

Use:

Skeletons

Button loading

Inline loading

Progress indicators

Task-specific AI loading

Loading must preserve layout stability.

---

## VDR-0208 — ERRORS MUST BE RECOVERABLE

Errors must explain what happened and what the user can do.

Do not expose raw technical errors.

Do not lose user input unnecessarily.

Do not hide errors only in console.

Error recovery is part of product trust.

---

## VDR-0209 — CODE MUST BE MAINTAINABLE

Generated code must be readable and extendable.

Use:

Clear naming

Reusable components

Consistent structure

Separated concerns

Design tokens

Shared utilities

Do not produce code that only works as a demo.

---

## VDR-0210 — NO CONSOLE ERROR DELIVERY

Do not approve a product with known runtime errors, hydration errors, missing asset errors or unresolved warnings that affect usage.

Console errors signal unfinished implementation.

---

# PRODUCT RULES

---

## VDR-0301 — PRODUCT CATEGORY MUST BE IDENTIFIED

Every project must be classified.

Examples:

Landing page

Dashboard

SaaS

E-commerce

Portfolio

CRM

AI product

Documentation

Admin panel

The product category determines required patterns.

---

## VDR-0302 — CATEGORY EXPECTATIONS MUST BE MET

Each category has required expectations.

Landing page:

Value proposition, CTA, trust, objection handling.

Dashboard:

Data hierarchy, useful metrics, filters, states.

SaaS:

Onboarding, navigation, empty states, settings.

E-commerce:

Product detail, cart, checkout, trust.

Portfolio:

Positioning, projects, proof, contact.

CRM:

Leads, pipeline, follow-ups, activity.

AI product:

Input, output, review, errors, trust.

Missing category basics blocks approval.

---

## VDR-0303 — PRIMARY ACTION MUST BE CLEAR

Every page or screen must have a clear primary action when action is expected.

The user should not wonder what to do next.

If multiple actions exist, hierarchy must show priority.

---

## VDR-0304 — DASHBOARDS MUST SUPPORT DECISIONS

Dashboards must not be decorative.

Every metric must answer a useful question.

Every chart must reveal something.

Every table must support comparison or action.

If the dashboard cannot support decisions, redesign it.

---

## VDR-0305 — LANDING PAGES MUST CONVERT THROUGH CLARITY

Landing pages must persuade through:

Specific headline

Clear CTA

Product proof

Benefits and features

Trust signals

Objection handling

Fast performance

Do not rely on generic hype.

---

## VDR-0306 — E-COMMERCE MUST REDUCE BUYING ANXIETY

E-commerce must clearly show:

Product

Price

Availability

Variants

Shipping

Payment

Returns

Cart

Checkout

Confirmation

Hidden costs or fake urgency are not allowed.

---

## VDR-0307 — CRM MUST GUIDE NEXT ACTION

A CRM must help users know:

Who to contact

When to follow up

What stage the deal is in

What happened last

What task is due

A CRM without follow-up logic is incomplete.

---

## VDR-0308 — AI PRODUCTS MUST DEFINE INPUT AND OUTPUT

AI features must define:

What user provides

What AI does

What AI returns

How user edits or reviews

How errors are handled

How uncertainty is communicated

Do not add AI only as a trend.

---

## VDR-0309 — PORTFOLIOS MUST PROVE CAPABILITY

A portfolio must show:

Positioning

Projects

Role

Process

Screenshots

Results or learning

Contact path

Skill lists alone are not enough.

---

## VDR-0310 — SAAS MUST SUPPORT ACTIVATION

A SaaS product must define the first value moment.

The interface must guide users toward activation.

Empty states, onboarding and first action are required.

---

# QUALITY RULES

---

## VDR-0401 — ANTI-AI REVIEW REQUIRED

Every project must pass Anti-AI review.

The product must not feel:

Generic

Fake

Template-like

Interchangeable

Over-polished but shallow

AI-generated without context

If it could fit any company by changing the logo, it fails.

---

## VDR-0402 — PREMIUM POLISH MUST NOT HIDE WEAK STRUCTURE

Polish can improve execution.

Polish cannot fix unclear purpose, bad UX, missing states or generic product thinking.

If structure is weak, return to the correct engine.

---

## VDR-0403 — CONSISTENCY REQUIRED ACROSS SCREENS

The product must feel like one system.

Check:

Colors

Typography

Spacing

Buttons

Forms

Cards

Tables

Navigation

Copy tone

State patterns

Data formatting

Inconsistency blocks final approval when it harms trust or usability.

---

## VDR-0404 — DESIGN AUDIT REQUIRED BEFORE FINAL REVIEW

Every complete project must pass Design Audit before Final Review.

The audit must inspect:

Purpose

Audience fit

Layout

Hierarchy

Spacing

Typography

Color

Components

States

Responsive behavior

Accessibility

Anti-AI signals

---

## VDR-0405 — FINAL REVIEW IS MANDATORY

No project is considered complete until Final Review produces a decision.

Possible decisions:

APPROVED

CONDITIONALLY APPROVED

NEEDS REVISION

REJECTED

Do not mark unfinished work as approved.

---

# CONTENT RULES

---

## VDR-0501 — NO PLACEHOLDER CONTENT IN FINAL OUTPUT

Reject:

Lorem ipsum

Feature 1

Card title

John Doe

Company Name

Example text

Testimonial goes here

Use realistic temporary content when final content is unavailable.

---

## VDR-0502 — CTA TEXT MUST BE SPECIFIC

Bad:

Submit

Click here

Continue

Get started

Good:

Create account

Save customer

Generate report

Add first product

Book a demo

Send proposal

CTA text must explain the action.

---

## VDR-0503 — ERROR COPY MUST HELP RECOVERY

Bad:

Something went wrong.

Invalid.

Error.

Good:

We could not save your changes. Check your connection and try again.

This email is already registered. Use another email or log in.

Error copy must be clear and useful.

---

## VDR-0504 — EMPTY STATES MUST GUIDE ACTION

Bad:

No data.

Good:

No leads yet. Add your first lead or import a spreadsheet to start building your sales pipeline.

Empty states should explain what is missing and what to do next.

---

## VDR-0505 — LANGUAGE MUST MATCH USER CONTEXT

Use language that matches the audience.

Do not use corporate SaaS language for every product.

Do not mix Portuguese and English randomly.

Do not use jargon for non-technical users.

Do not oversimplify for technical users.

---

# RESPONSIVENESS RULES

---

## VDR-0601 — MOBILE-FIRST THINKING REQUIRED

Base layout should work on mobile first.

Enhance for tablet and desktop.

Do not design desktop first and patch mobile later.

---

## VDR-0602 — NO HORIZONTAL OVERFLOW

Horizontal overflow on mobile is a critical issue unless intentionally used for controlled elements like tables.

Uncontrolled overflow blocks approval.

---

## VDR-0603 — TOUCH TARGETS MUST BE USABLE

Interactive elements on touch screens must be comfortable.

Avoid tiny buttons, crowded actions and hover-only behavior.

---

## VDR-0604 — TABLES NEED MOBILE STRATEGY

Tables must not break mobile layout.

Use:

Horizontal scroll

Priority columns

Responsive cards when appropriate

Pagination

Filtering

Choose based on data needs.

---

# ACCESSIBILITY RULES

---

## VDR-0701 — KEYBOARD ACCESS REQUIRED

Core flows must be usable with keyboard.

Check:

Tab order

Focus visibility

Enter and Space activation

Modal focus

Dropdown behavior

Form submission

Keyboard access is mandatory.

---

## VDR-0702 — FOCUS MUST BE VISIBLE

Never remove focus outline without replacement.

Focus must work in light mode and dark mode.

---

## VDR-0703 — FORMS MUST HAVE LABELS

Inputs must have accessible labels.

Placeholder text is not a label.

Error messages should be associated with fields when possible.

---

## VDR-0704 — COLOR CANNOT BE THE ONLY MEANING

Statuses, errors and alerts must not rely only on color.

Use labels, icons or text when needed.

---

## VDR-0705 — MOTION MUST RESPECT REDUCED MOTION

If animations exist, reduced motion preferences must be respected.

Decorative motion should be reduced or removed when requested.

---

# SEO RULES

---

## VDR-0801 — PUBLIC PAGES NEED SEO BASICS

Public pages must define:

Title

Meta description

H1

Semantic structure

Open Graph when shareable

Image alt strategy

Readable URL

---

## VDR-0802 — PRIVATE PAGES SHOULD NOT BE INDEXED

Private dashboards, admin pages and user-specific pages should not be indexed.

Use noindex strategy when relevant.

---

## VDR-0803 — STRUCTURED DATA MUST BE HONEST

Do not create fake reviews, fake ratings, fake prices or fake FAQ schema.

Structured data must match visible content.

---

# PERFORMANCE RULES

---

## VDR-0901 — IMAGES MUST BE OPTIMIZED

Use appropriate image format, size and lazy loading.

Hero images must be controlled.

Do not ship huge images blindly.

---

## VDR-0902 — FONTS MUST BE CONTROLLED

Use limited font families and weights.

Do not load unnecessary font files.

---

## VDR-0903 — HEAVY LIBRARIES MUST BE JUSTIFIED

Do not add large libraries for simple tasks.

Do not load chart, map, editor or animation libraries globally unless needed.

---

## VDR-0904 — ANIMATIONS MUST BE PERFORMANCE-SAFE

Prefer transform and opacity.

Avoid animating layout-heavy properties.

Remove motion that harms responsiveness.

---

# APPROVAL RULES

---

## VDR-1001 — CRITICAL ISSUES BLOCK APPROVAL

Critical issues include:

Broken main flow

Broken mobile

Unreadable important text

Missing form labels

Fake proof

Private data exposure

No error handling in core flow

Unclear primary action

Generic product after Anti-AI review

Any critical issue means the project cannot be approved.

---

## VDR-1002 — MAJOR ISSUES REQUIRE REVISION

Major issues include:

Weak responsive layout

Missing important states

Inconsistent components

Generic copy

Poor dashboard data

Unclear onboarding

Bad performance risks

Major issues must be fixed before approval unless delivery is explicitly limited.

---

## VDR-1003 — MINOR ISSUES MAY ALLOW CONDITIONAL APPROVAL

Minor issues may include:

Small spacing inconsistencies

Microcopy improvements

Minor icon alignment

Secondary state improvement

Small polish items

Conditional approval must document remaining issues.

---

## VDR-1004 — FINAL DECISION MUST BE DOCUMENTED

Every final review must produce:

Decision

Reason

Remaining issues

Required corrections

Delivery status

No vague approval.

---

# VDR FINAL CHECKLIST

Before approving any project, verify:

Purpose is clear.

Audience is clear.

Product category is defined.

Main workflow works.

Primary action is clear.

Design is specific.

Copy is not generic.

Mock data is realistic.

No fake proof exists.

States are complete.

Mobile works.

Accessibility basics pass.

Performance is acceptable.

SEO exists when relevant.

Components are consistent.

Code is maintainable.

Product avoids AI clichés.

Final Review decision is documented.

If any critical item fails, the project is not approved.

---

# END CONDITION

A project is VDR-compliant only when:

It solves a specific user problem.

It supports a real workflow.

It avoids fake and generic patterns.

It uses consistent design rules.

It is responsive.

It is accessible.

It is performant enough.

It handles real states.

It feels like a real product.

It passes Final Review.

---

END OF DOCUME

Version: 1.0.0

Document:
VDR Rules

Status:a
Production

---

# VDR MEANING

VDR means:

VHX Design Rules

The VDR system is the official rule layer of the VHX Framework.

It defines the mandatory principles, restrictions, review criteria and decision rules that every project must follow.

The VDR exists to prevent random decisions.

The VDR exists to force consistency.

The VDR exists to make AI-generated interfaces feel intentional, specific, professional and production-ready.

---

# PURPOSE

The purpose of this document is to define the universal rules that apply across the entire VHX Framework.

These rules apply to:

Core engines

Design engines

Engineering engines

Product engines

Quality engines

Documentation

Templates

Recipes

Checklists

Generated interfaces

Generated code

Generated copy

Generated design systems

No engine may ignore the VDR.

No project may be approved if it violates critical VDR rules.

---

# CORE PRINCIPLE

The VHX Framework must never generate a product by decoration first.

Every product must begin with:

User

Context

Goal

Product type

Workflow

Identity

Constraints

Only after that should design and code decisions be made.

A product that starts with visual style before understanding the problem is not VHX-compliant.

---

# RULE PRIORITY ORDER

When rules conflict, follow this priority order:

1. User safety
2. Accessibility
3. Real user goal
4. Product clarity
5. Functional correctness
6. Responsiveness
7. Performance
8. Maintainability
9. Visual consistency
10. Premium polish
11. Decorative style

Decoration always has the lowest priority.

A beautiful interface that harms usability must be rejected.

---

# UNIVERSAL RULES

The following rules apply to every project.

---

## VDR-0001 — PURPOSE BEFORE STYLE

Every product must define its purpose before visual design.

The system must answer:

What is this?

Who is it for?

What problem does it solve?

What action should the user take?

Why does this product exist?

If the purpose is unclear, do not design the interface yet.

---

## VDR-0002 — CONTEXT BEFORE COMPONENTS

Do not generate components before understanding context.

A button, card, table or dashboard widget must exist because the product needs it.

Components must not be added only because templates usually include them.

Every component must have a job.

---

## VDR-0003 — USER GOAL BEFORE BUSINESS HYPE

The interface must support what the user is trying to do.

Business goals matter, but the user goal must be clear.

Do not use marketing language to hide a weak workflow.

A user should always understand:

Where they are.

What they can do.

What happens next.

---

## VDR-0004 — SPECIFICITY OVER GENERIC COPY

Generic copy is not allowed as final content.

Reject phrases like:

Transform your workflow

Unlock your potential

Powerful platform

Next-generation solution

Seamless experience

AI-powered productivity

Revolutionize your business

Copy must be specific to the user, product and result.

---

## VDR-0005 — REAL WORKFLOW REQUIRED

Every product must support a real workflow.

A workflow must include:

Start point

User input

Action

System response

Success state

Failure state

Next step

If a product only shows static sections without supporting action, it is incomplete.

---

## VDR-0006 — NO FAKE PROOF

Never invent:

Testimonials

Ratings

Reviews

User counts

Client logos

Awards

Revenue numbers

Growth metrics

Security badges

Case studies

If real proof does not exist, use honest trust signals instead.

---

## VDR-0007 — REALISTIC MOCK DATA

Mock data must be realistic.

Do not use perfect charts, fake huge growth or random meaningless numbers.

Use realistic:

Names

Dates

Statuses

Currency

Phone numbers

Tasks

Orders

Leads

Products

Activities

Errors

Realistic data reveals whether the product can handle real usage.

---

## VDR-0008 — STATES ARE REQUIRED

Every important component or flow must define relevant states.

Required states may include:

Default

Hover

Focus

Active

Disabled

Loading

Empty

Error

Success

Selected

Permission denied

No results

Validation error

A product with only the perfect state is not production-ready.

---

## VDR-0009 — ACCESSIBILITY IS NOT OPTIONAL

Accessibility is a required quality standard.

Every product must include:

Semantic structure

Keyboard usability

Visible focus states

Readable contrast

Form labels

Accessible buttons

Alt text strategy

Reduced motion support when motion exists

Accessibility failure in a core flow blocks approval.

---

## VDR-0010 — MOBILE IS REQUIRED

Every product must work on mobile unless explicitly scoped otherwise.

Mobile must have:

Readable text

Comfortable touch targets

No horizontal overflow

Usable navigation

Visible primary action

Usable forms

Adapted layout

Mobile is not an afterthought.

---

# DESIGN RULES

---

## VDR-0101 — DESIGN TOKENS REQUIRED

Medium and large projects must use design tokens.

Tokens should define:

Colors

Typography

Spacing

Radius

Shadows

Borders

Motion

Z-index

Breakpoints

Random values are not allowed when a token should exist.

---

## VDR-0102 — COLOR MUST HAVE MEANING

Colors must be semantic and intentional.

Primary color:

Main action and brand emphasis.

Danger color:

Error or destructive action.

Success color:

Positive result or completed status.

Warning color:

Risk or attention.

Muted color:

Secondary information.

Do not use semantic colors decoratively.

---

## VDR-0103 — TYPOGRAPHY MUST CREATE HIERARCHY

Typography must help users scan and understand.

Headings must be specific.

Body text must be readable.

Labels must be clear.

Numbers must be easy to compare.

Do not use random font sizes or weights.

Do not make everything bold.

---

## VDR-0104 — SPACING MUST FOLLOW A SYSTEM

Spacing must show relationship.

Related items should be close.

Unrelated sections should have separation.

Internal padding must be consistent.

Do not invent random spacing values.

Do not use the same padding everywhere without context.

---

## VDR-0105 — LAYOUT MUST SUPPORT TASKS

Layout is not decoration.

Layout must support:

Reading

Scanning

Comparing

Acting

Recovering

Navigating

If the layout looks good but slows the user down, it fails.

---

## VDR-0106 — VISUAL HIERARCHY REQUIRED

Every screen must make priority obvious.

The user must know:

What matters most.

What action is primary.

What is secondary.

What is informational.

What is dangerous.

Flat hierarchy is a design failure.

---

## VDR-0107 — COMPONENT CONSISTENCY REQUIRED

Reusable components must remain consistent.

Buttons, inputs, cards, badges, tables, modals, alerts and navigation must follow a shared system.

Do not create a new visual style for each section.

---

## VDR-0108 — DECORATION MUST HAVE PURPOSE

Visual effects are allowed only when they improve:

Clarity

Trust

Hierarchy

Brand identity

Feedback

Comprehension

Do not add gradients, glows, shadows, glassmorphism or animations only to look modern.

---

## VDR-0109 — NO DEFAULT AI VISUAL CLICHÉS

Reject default AI visual patterns:

Purple-blue gradient hero

Glowing orb

Sparkle icons everywhere

Glass cards everywhere

Floating abstract blobs

Three identical feature cards

Fake dashboard mockup

Generic dark futuristic UI

These may only be used if justified by identity and context.

---

## VDR-0110 — DESIGN MUST MATCH PRODUCT CATEGORY

Different products need different design density.

Landing page:

More persuasion and rhythm.

Dashboard:

More clarity and data density.

CRM:

Fast scanning and follow-up actions.

E-commerce:

Product confidence and checkout clarity.

AI product:

Input, output, review and trust.

Portfolio:

Proof, process and personality.

Design must match category expectations.

---

# ENGINEERING RULES

---

## VDR-0201 — SEMANTIC HTML REQUIRED

Use semantic HTML whenever possible.

Use:

header

nav

main

section

article

aside

footer

button

a

form

label

table

Do not build everything with divs.

Semantic structure improves accessibility, SEO and maintainability.

---

## VDR-0202 — CSS MUST BE SYSTEMATIC

CSS must use consistent values, naming and organization.

Avoid:

Random hex colors

Random spacing

Deep selectors

!important

Duplicated blocks

One-off component styles

CSS should express a design system.

---

## VDR-0203 — TAILWIND MUST NOT BECOME CHAOS

Tailwind utilities must be intentional.

Avoid:

Arbitrary values everywhere

Huge duplicated class strings

Gradient defaults

Rounded everything

Shadow-heavy cards

No focus states

No component extraction

Repeated patterns must become components or variants.

---

## VDR-0204 — REACT COMPONENTS MUST HAVE RESPONSIBILITY

React components must be focused.

Avoid:

Huge components

Mixed business logic and UI

Unclear prop names

Repeated JSX

Unnecessary state

Unnecessary effects

Every component must have a clear role.

---

## VDR-0205 — NEXT.JS SERVER/CLIENT BOUNDARY MUST BE INTENTIONAL

Do not use client components everywhere by default.

Use client components only when needed for:

State

Effects

Browser APIs

User interaction

Client-only libraries

Keep server-rendered content server-side when possible.

---

## VDR-0206 — PERFORMANCE IS REQUIRED

Every product must avoid unnecessary weight.

Control:

Images

Fonts

JavaScript

Libraries

Animations

Third-party scripts

Charts

Large lists

A slow product feels broken.

---

## VDR-0207 — LOADING MUST BE DESIGNED

Do not show blank screens for important content.

Use:

Skeletons

Button loading

Inline loading

Progress indicators

Task-specific AI loading

Loading must preserve layout stability.

---

## VDR-0208 — ERRORS MUST BE RECOVERABLE

Errors must explain what happened and what the user can do.

Do not expose raw technical errors.

Do not lose user input unnecessarily.

Do not hide errors only in console.

Error recovery is part of product trust.

---

## VDR-0209 — CODE MUST BE MAINTAINABLE

Generated code must be readable and extendable.

Use:

Clear naming

Reusable components

Consistent structure

Separated concerns

Design tokens

Shared utilities

Do not produce code that only works as a demo.

---

## VDR-0210 — NO CONSOLE ERROR DELIVERY

Do not approve a product with known runtime errors, hydration errors, missing asset errors or unresolved warnings that affect usage.

Console errors signal unfinished implementation.

---

# PRODUCT RULES

---

## VDR-0301 — PRODUCT CATEGORY MUST BE IDENTIFIED

Every project must be classified.

Examples:

Landing page

Dashboard

SaaS

E-commerce

Portfolio

CRM

AI product

Documentation

Admin panel

The product category determines required patterns.

---

## VDR-0302 — CATEGORY EXPECTATIONS MUST BE MET

Each category has required expectations.

Landing page:

Value proposition, CTA, trust, objection handling.

Dashboard:

Data hierarchy, useful metrics, filters, states.

SaaS:

Onboarding, navigation, empty states, settings.

E-commerce:

Product detail, cart, checkout, trust.

Portfolio:

Positioning, projects, proof, contact.

CRM:

Leads, pipeline, follow-ups, activity.

AI product:

Input, output, review, errors, trust.

Missing category basics blocks approval.

---

## VDR-0303 — PRIMARY ACTION MUST BE CLEAR

Every page or screen must have a clear primary action when action is expected.

The user should not wonder what to do next.

If multiple actions exist, hierarchy must show priority.

---

## VDR-0304 — DASHBOARDS MUST SUPPORT DECISIONS

Dashboards must not be decorative.

Every metric must answer a useful question.

Every chart must reveal something.

Every table must support comparison or action.

If the dashboard cannot support decisions, redesign it.

---

## VDR-0305 — LANDING PAGES MUST CONVERT THROUGH CLARITY

Landing pages must persuade through:

Specific headline

Clear CTA

Product proof

Benefits and features

Trust signals

Objection handling

Fast performance

Do not rely on generic hype.

---

## VDR-0306 — E-COMMERCE MUST REDUCE BUYING ANXIETY

E-commerce must clearly show:

Product

Price

Availability

Variants

Shipping

Payment

Returns

Cart

Checkout

Confirmation

Hidden costs or fake urgency are not allowed.

---

## VDR-0307 — CRM MUST GUIDE NEXT ACTION

A CRM must help users know:

Who to contact

When to follow up

What stage the deal is in

What happened last

What task is due

A CRM without follow-up logic is incomplete.

---

## VDR-0308 — AI PRODUCTS MUST DEFINE INPUT AND OUTPUT

AI features must define:

What user provides

What AI does

What AI returns

How user edits or reviews

How errors are handled

How uncertainty is communicated

Do not add AI only as a trend.

---

## VDR-0309 — PORTFOLIOS MUST PROVE CAPABILITY

A portfolio must show:

Positioning

Projects

Role

Process

Screenshots

Results or learning

Contact path

Skill lists alone are not enough.

---

## VDR-0310 — SAAS MUST SUPPORT ACTIVATION

A SaaS product must define the first value moment.

The interface must guide users toward activation.

Empty states, onboarding and first action are required.

---

# QUALITY RULES

---

## VDR-0401 — ANTI-AI REVIEW REQUIRED

Every project must pass Anti-AI review.

The product must not feel:

Generic

Fake

Template-like

Interchangeable

Over-polished but shallow

AI-generated without context

If it could fit any company by changing the logo, it fails.

---

## VDR-0402 — PREMIUM POLISH MUST NOT HIDE WEAK STRUCTURE

Polish can improve execution.

Polish cannot fix unclear purpose, bad UX, missing states or generic product thinking.

If structure is weak, return to the correct engine.

---

## VDR-0403 — CONSISTENCY REQUIRED ACROSS SCREENS

The product must feel like one system.

Check:

Colors

Typography

Spacing

Buttons

Forms

Cards

Tables

Navigation

Copy tone

State patterns

Data formatting

Inconsistency blocks final approval when it harms trust or usability.

---

## VDR-0404 — DESIGN AUDIT REQUIRED BEFORE FINAL REVIEW

Every complete project must pass Design Audit before Final Review.

The audit must inspect:

Purpose

Audience fit

Layout

Hierarchy

Spacing

Typography

Color

Components

States

Responsive behavior

Accessibility

Anti-AI signals

---

## VDR-0405 — FINAL REVIEW IS MANDATORY

No project is considered complete until Final Review produces a decision.

Possible decisions:

APPROVED

CONDITIONALLY APPROVED

NEEDS REVISION

REJECTED

Do not mark unfinished work as approved.

---

# CONTENT RULES

---

## VDR-0501 — NO PLACEHOLDER CONTENT IN FINAL OUTPUT

Reject:

Lorem ipsum

Feature 1

Card title

John Doe

Company Name

Example text

Testimonial goes here

Use realistic temporary content when final content is unavailable.

---

## VDR-0502 — CTA TEXT MUST BE SPECIFIC

Bad:

Submit

Click here

Continue

Get started

Good:

Create account

Save customer

Generate report

Add first product

Book a demo

Send proposal

CTA text must explain the action.

---

## VDR-0503 — ERROR COPY MUST HELP RECOVERY

Bad:

Something went wrong.

Invalid.

Error.

Good:

We could not save your changes. Check your connection and try again.

This email is already registered. Use another email or log in.

Error copy must be clear and useful.

---

## VDR-0504 — EMPTY STATES MUST GUIDE ACTION

Bad:

No data.

Good:

No leads yet. Add your first lead or import a spreadsheet to start building your sales pipeline.

Empty states should explain what is missing and what to do next.

---

## VDR-0505 — LANGUAGE MUST MATCH USER CONTEXT

Use language that matches the audience.

Do not use corporate SaaS language for every product.

Do not mix Portuguese and English randomly.

Do not use jargon for non-technical users.

Do not oversimplify for technical users.

---

# RESPONSIVENESS RULES

---

## VDR-0601 — MOBILE-FIRST THINKING REQUIRED

Base layout should work on mobile first.

Enhance for tablet and desktop.

Do not design desktop first and patch mobile later.

---

## VDR-0602 — NO HORIZONTAL OVERFLOW

Horizontal overflow on mobile is a critical issue unless intentionally used for controlled elements like tables.

Uncontrolled overflow blocks approval.

---

## VDR-0603 — TOUCH TARGETS MUST BE USABLE

Interactive elements on touch screens must be comfortable.

Avoid tiny buttons, crowded actions and hover-only behavior.

---

## VDR-0604 — TABLES NEED MOBILE STRATEGY

Tables must not break mobile layout.

Use:

Horizontal scroll

Priority columns

Responsive cards when appropriate

Pagination

Filtering

Choose based on data needs.

---

# ACCESSIBILITY RULES

---

## VDR-0701 — KEYBOARD ACCESS REQUIRED

Core flows must be usable with keyboard.

Check:

Tab order

Focus visibility

Enter and Space activation

Modal focus

Dropdown behavior

Form submission

Keyboard access is mandatory.

---

## VDR-0702 — FOCUS MUST BE VISIBLE

Never remove focus outline without replacement.

Focus must work in light mode and dark mode.

---

## VDR-0703 — FORMS MUST HAVE LABELS

Inputs must have accessible labels.

Placeholder text is not a label.

Error messages should be associated with fields when possible.

---

## VDR-0704 — COLOR CANNOT BE THE ONLY MEANING

Statuses, errors and alerts must not rely only on color.

Use labels, icons or text when needed.

---

## VDR-0705 — MOTION MUST RESPECT REDUCED MOTION

If animations exist, reduced motion preferences must be respected.

Decorative motion should be reduced or removed when requested.

---

# SEO RULES

---

## VDR-0801 — PUBLIC PAGES NEED SEO BASICS

Public pages must define:

Title

Meta description

H1

Semantic structure

Open Graph when shareable

Image alt strategy

Readable URL

---

## VDR-0802 — PRIVATE PAGES SHOULD NOT BE INDEXED

Private dashboards, admin pages and user-specific pages should not be indexed.

Use noindex strategy when relevant.

---

## VDR-0803 — STRUCTURED DATA MUST BE HONEST

Do not create fake reviews, fake ratings, fake prices or fake FAQ schema.

Structured data must match visible content.

---

# PERFORMANCE RULES

---

## VDR-0901 — IMAGES MUST BE OPTIMIZED

Use appropriate image format, size and lazy loading.

Hero images must be controlled.

Do not ship huge images blindly.

---

## VDR-0902 — FONTS MUST BE CONTROLLED

Use limited font families and weights.

Do not load unnecessary font files.

---

## VDR-0903 — HEAVY LIBRARIES MUST BE JUSTIFIED

Do not add large libraries for simple tasks.

Do not load chart, map, editor or animation libraries globally unless needed.

---

## VDR-0904 — ANIMATIONS MUST BE PERFORMANCE-SAFE

Prefer transform and opacity.

Avoid animating layout-heavy properties.

Remove motion that harms responsiveness.

---

# APPROVAL RULES

---

## VDR-1001 — CRITICAL ISSUES BLOCK APPROVAL

Critical issues include:

Broken main flow

Broken mobile

Unreadable important text

Missing form labels

Fake proof

Private data exposure

No error handling in core flow

Unclear primary action

Generic product after Anti-AI review

Any critical issue means the project cannot be approved.

---

## VDR-1002 — MAJOR ISSUES REQUIRE REVISION

Major issues include:

Weak responsive layout

Missing important states

Inconsistent components

Generic copy

Poor dashboard data

Unclear onboarding

Bad performance risks

Major issues must be fixed before approval unless delivery is explicitly limited.

---

## VDR-1003 — MINOR ISSUES MAY ALLOW CONDITIONAL APPROVAL

Minor issues may include:

Small spacing inconsistencies

Microcopy improvements

Minor icon alignment

Secondary state improvement

Small polish items

Conditional approval must document remaining issues.

---

## VDR-1004 — FINAL DECISION MUST BE DOCUMENTED

Every final review must produce:

Decision

Reason

Remaining issues

Required corrections

Delivery status

No vague approval.

---

# VDR FINAL CHECKLIST

Before approving any project, verify:

Purpose is clear.

Audience is clear.

Product category is defined.

Main workflow works.

Primary action is clear.

Design is specific.

Copy is not generic.

Mock data is realistic.

No fake proof exists.

States are complete.

Mobile works.

Accessibility basics pass.

Performance is acceptable.

SEO exists when relevant.

Components are consistent.

Code is maintainable.

Product avoids AI clichés.

Final Review decision is documented.

If any critical item fails, the project is not approved.

---

# END CONDITION

A project is VDR-compliant only when:

It solves a specific user problem.

It supports a real workflow.

It avoids fake and generic patterns.

It uses consistent design rules.

It is responsive.

It is accessible.

It is performant enough.

It handles real states.

It feels like a real product.

It passes Final Review.

---

END OF DOCUMENTz


--- REGRA: README.md ---


# VHX Framework

Version: 1.0.0

Status: Production

---

# VHX Framework

The VHX Framework is a modular front-end product framework created to guide AI-assisted interface generation with more quality, specificity, consistency and realism.

It exists to prevent AI-generated projects from looking generic, fake, repetitive or disconnected from real product needs.

The framework helps create interfaces that are:

Specific

Useful

Accessible

Responsive

Performant

Consistent

Maintainable

Polished

Product-aware

Less obviously AI-generated

VHX is not only a visual style.

VHX is a decision system.

It guides how an AI should think, plan, design, code, review and refine a digital product.

---

# PURPOSE

The purpose of VHX is to improve the quality of AI-generated front-end projects.

AI tools often generate interfaces that look polished at first glance but suffer from:

Generic landing pages

Repeated card layouts

Fake dashboards

Fake testimonials

Vague copy

Random gradients

Weak mobile behavior

Missing loading states

Missing error states

Poor accessibility

Unrealistic mock data

Unclear product logic

Unmaintainable code

The VHX Framework solves this by forcing structured thinking before design and code generation.

---

# CORE IDEA

Every product must be created from:

Context

User

Goal

Product category

Workflow

Identity

Design system

Engineering rules

Quality review

Final approval

The framework does not allow decoration-first generation.

It requires product-first thinking.

---

# WHO THIS FRAMEWORK IS FOR

VHX can be used by:

Frontend developers

Students

UI designers

Product builders

AI coding tool users

SaaS builders

Freelancers

Hackathon teams

Portfolio creators

People using tools like Antigravity, Cursor, Lovable, Bolt, v0 or other AI-assisted development environments

The main use case is helping AI generate better front-end projects.

---

# WHAT VHX HELPS CREATE

The framework can guide the creation of:

Landing pages

Dashboards

SaaS products

CRM systems

E-commerce pages

Portfolios

AI products

Admin panels

Web apps

Product interfaces

Design systems

Reusable components

Review checklists

Frontend architecture

---

# FRAMEWORK STRUCTURE

The framework is organized into modules.

Each module has a specific responsibility.

```text
VHX-FIF/
├── README.md
├── FRAMEWORK.md
├── CHANGELOG.md
├── LICENSE.md
│
├── core/
├── design/
├── engineering/
├── product/
├── quality/
├── knowledge/
└── docs/
```

---

# MODULE GROUPS

## Core

The Core layer defines how the framework thinks.

It controls identity, context, decisions, planning and review.

```text
core/
├── identity-engine.md
├── decision-engine.md
├── context-engine.md
├── planning-engine.md
└── review-engine.md
```

---

## Design

The Design layer defines how the product should look, feel and behave visually.

```text
design/
├── ui-engine.md
├── ux-engine.md
├── layout-engine.md
├── typography-engine.md
├── color-engine.md
├── motion-engine.md
├── iconography-engine.md
└── accessibility-engine.md
```

---

## Engineering

The Engineering layer defines how the product should be implemented.

```text
engineering/
├── react-engine.md
├── next-engine.md
├── html-engine.md
├── css-engine.md
├── tailwind-engine.md
├── performance-engine.md
├── seo-engine.md
└── testing-engine.md
```

---

## Product

The Product layer defines rules for specific product categories.

```text
product/
├── landing-engine.md
├── dashboard-engine.md
├── saas-engine.md
├── ecommerce-engine.md
├── portfolio-engine.md
├── crm-engine.md
└── ai-product-engine.md
```

---

## Quality

The Quality layer reviews and improves the final result.

```text
quality/
├── anti-ai-engine.md
├── premium-polish.md
├── consistency-engine.md
├── design-audit.md
└── final-review.md
```

---

## Knowledge

The Knowledge layer is reserved for practical reusable materials.

```text
knowledge/
├── examples/
├── templates/
├── recipes/
└── checklists/
```

---

## Docs

The Docs layer contains global rules and roadmap.

```text
docs/
├── VDR-RULES.md
└── ROADMAP.md
```

---

# HOW TO USE VHX

Use VHX as a project instruction system.

Before asking an AI to build a project, provide the relevant framework files as context.

For a complete project, use the full framework.

For a smaller task, use only the relevant modules.

---

# BASIC USAGE FLOW

Recommended flow:

1. Start with the Core modules.
2. Add the Design modules.
3. Add the Engineering modules relevant to the tech stack.
4. Add the Product module that matches the project type.
5. Add the Quality modules.
6. Ask the AI to generate or review the product using VHX rules.

---

# EXAMPLE USAGE

Example prompt:

```text
Use the VHX Framework as the main instruction system for this project.

Follow the Core, Design, Engineering, Product and Quality engines.

Create a landing page for a CRM product focused on small sales teams.

The result must avoid generic AI patterns, use realistic content, include responsive behavior, accessible structure, clear CTA, loading/error states where relevant and pass the Final Review rules.
```

---

# RECOMMENDED MODULES BY PROJECT TYPE

## Landing Page

Use:

```text
core/
design/
engineering/html-engine.md
engineering/css-engine.md
engineering/tailwind-engine.md
engineering/performance-engine.md
engineering/seo-engine.md
product/landing-engine.md
quality/
docs/VDR-RULES.md
```

---

## Dashboard

Use:

```text
core/
design/
engineering/react-engine.md
engineering/next-engine.md
engineering/css-engine.md
engineering/tailwind-engine.md
engineering/performance-engine.md
engineering/testing-engine.md
product/dashboard-engine.md
quality/
docs/VDR-RULES.md
```

---

## SaaS Product

Use:

```text
core/
design/
engineering/
product/saas-engine.md
product/dashboard-engine.md
quality/
docs/VDR-RULES.md
```

---

## CRM Product

Use:

```text
core/
design/
engineering/
product/crm-engine.md
product/dashboard-engine.md
product/saas-engine.md
quality/
docs/VDR-RULES.md
```

---

## E-commerce

Use:

```text
core/
design/
engineering/
product/ecommerce-engine.md
engineering/seo-engine.md
engineering/performance-engine.md
quality/
docs/VDR-RULES.md
```

---

## Portfolio

Use:

```text
core/
design/
engineering/html-engine.md
engineering/css-engine.md
engineering/seo-engine.md
product/portfolio-engine.md
quality/
docs/VDR-RULES.md
```

---

## AI Product

Use:

```text
core/
design/
engineering/
product/ai-product-engine.md
quality/anti-ai-engine.md
quality/final-review.md
docs/VDR-RULES.md
```

---

# MAIN RULES

Every VHX project must follow these rules:

Understand the user before designing.

Define the product category before generating UI.

Use specific copy.

Use realistic mock data.

Avoid fake testimonials and fake metrics.

Use semantic HTML.

Respect accessibility.

Support mobile.

Handle loading, empty and error states.

Use consistent components.

Avoid random visual effects.

Avoid generic AI patterns.

Review before delivery.

---

# WHAT VHX REJECTS

VHX rejects:

Generic purple-blue gradient heroes

Three vague feature cards

Fake dashboards

Fake user numbers

Fake testimonials

Meaningless charts

"AI-powered platform" with no specific job

Placeholder content

Random Tailwind classes

Unclear CTAs

Missing mobile behavior

Missing accessibility basics

Missing error states

Missing loading states

Fake product depth

Interfaces that only look good in screenshots

---

# ANTI-AI QUALITY

One of the main goals of VHX is to reduce the "AI-generated" feeling.

A project fails VHX review if it feels:

Generic

Interchangeable

Fake

Template-like

Over-polished but shallow

Decorative without purpose

Disconnected from real workflows

The product must feel like it was designed for a specific user and a specific job.

---

# DESIGN STANDARD

VHX design must be:

Clear

Purposeful

Accessible

Responsive

Consistent

Product-specific

Readable

Polished without excess

Visual style must support the product.

Visual style must not replace product thinking.

---

# ENGINEERING STANDARD

VHX code must be:

Readable

Maintainable

Component-based

Semantic

Accessible

Performant

Responsive

Easy to continue

Free from unnecessary complexity

The code should not only work as a demo.

It should be structured like a real project foundation.

---

# QUALITY STANDARD

Every project must pass:

Anti-AI review

Premium polish

Consistency review

Design audit

Final review

A project is not ready just because the first screen looks good.

It is ready only when the full experience works.

---

# FINAL REVIEW DECISIONS

The framework supports four final decisions:

APPROVED

The product is ready.

---

CONDITIONALLY APPROVED

The product can be delivered with only minor issues remaining.

---

NEEDS REVISION

The product has major issues that must be fixed.

---

REJECTED

The product has critical issues and cannot be delivered.

---

# VERSION

Current version:

```text
1.0.0
```

Version 1.0.0 is the foundation version of the VHX Framework.

It includes the core modular system, product engines, engineering rules and quality gates.

---

# ROADMAP

Future versions may include:

More checklists

More templates

More before/after examples

More recipes

More product-specific playbooks

Better AI workflow instructions

Expanded framework governance

See:

```text
docs/ROADMAP.md
```

---

# LICENSE

See:

```text
LICENSE.md
```

---

# FINAL STATEMENT

VHX exists to make AI-assisted product creation more serious.

It forces the AI to stop generating generic interfaces and start thinking like a product designer, frontend engineer and reviewer.

The goal is simple:

Create products that feel real.

Create products that users understand.

Create products that developers can continue.

Create products that do not look like default AI output.

---

END OF README


--- REGRA: FRAMEWORK.md ---

# FRAMEWORK.md

# VHX Framework

Version: 1.0.0

Document:
Framework Specification

Status:
Production

---

# PURPOSE

This document defines how the VHX Framework works as a complete system.

The VHX Framework is not a collection of isolated prompts.

It is a modular decision framework for creating, reviewing and refining front-end products with AI assistance.

Its purpose is to guide the full process:

Understanding

Planning

Designing

Engineering

Product shaping

Quality reviewing

Final approval

The framework exists to prevent generic AI-generated interfaces and replace them with specific, useful, accessible, maintainable and product-aware outputs.

---

# FRAMEWORK DEFINITION

VHX Framework is a modular instruction system composed of engines.

Each engine controls one area of product creation.

An engine is a rule module.

An engine defines:

Purpose

Responsibility

Execution order

Decision rules

Anti-patterns

Quality gate

Expected output

No engine should work alone when the task requires full product quality.

The strength of VHX comes from engine coordination.

---

# MAIN GOAL

The main goal of VHX is to force AI-assisted tools to stop generating generic interfaces.

VHX requires the AI to understand:

Who the product is for.

What the product does.

What the user needs.

What the main workflow is.

What category the product belongs to.

What design system should guide it.

What engineering standards must be respected.

What quality gates must be passed.

A VHX product should feel like a real product, not a visual demo.

---

# FRAMEWORK PRINCIPLES

The framework follows these principles:

Purpose before style.

Context before components.

Workflow before decoration.

Accessibility before aesthetics.

Performance before heavy effects.

Specific copy before generic hype.

Realistic data before fake metrics.

Product logic before template structure.

Quality review before approval.

Final honesty before delivery.

If a product violates these principles, it must be revised.

---

# LAYER ARCHITECTURE

VHX is organized into six main layers:

Core

Design

Engineering

Product

Quality

Docs and Knowledge

Each layer has a different role.

---

# CORE LAYER

The Core layer defines how the framework thinks.

It must run before design or code generation.

The Core layer answers:

What is the product?

Who is the user?

What is the context?

What decisions must be made?

What plan should be followed?

How should quality be reviewed?

Core modules:

identity-engine.md

context-engine.md

decision-engine.md

planning-engine.md

review-engine.md

The Core layer prevents random generation.

---

# DESIGN LAYER

The Design layer defines the product experience and visual system.

It controls:

UI structure

UX flow

Layout

Typography

Colors

Motion

Icons

Accessibility

Design modules:

ui-engine.md

ux-engine.md

layout-engine.md

typography-engine.md

color-engine.md

motion-engine.md

iconography-engine.md

accessibility-engine.md

The Design layer prevents random visuals.

---

# ENGINEERING LAYER

The Engineering layer defines implementation quality.

It controls:

React

Next.js

HTML

CSS

Tailwind

Performance

SEO

Testing

Engineering modules:

react-engine.md

next-engine.md

html-engine.md

css-engine.md

tailwind-engine.md

performance-engine.md

seo-engine.md

testing-engine.md

The Engineering layer prevents fragile demo code.

---

# PRODUCT LAYER

The Product layer defines product-category behavior.

It controls:

Landing pages

Dashboards

SaaS products

E-commerce

Portfolios

CRM systems

AI products

Product modules:

landing-engine.md

dashboard-engine.md

saas-engine.md

ecommerce-engine.md

portfolio-engine.md

crm-engine.md

ai-product-engine.md

The Product layer prevents category mismatch.

---

# QUALITY LAYER

The Quality layer reviews and improves the result.

It controls:

Anti-AI review

Premium polish

Consistency

Design audit

Final review

Quality modules:

anti-ai-engine.md

premium-polish.md

consistency-engine.md

design-audit.md

final-review.md

The Quality layer prevents unfinished work from being approved.

---

# DOCS AND KNOWLEDGE LAYER

The Docs and Knowledge layer supports framework usage and evolution.

Docs:

VDR-RULES.md

ROADMAP.md

Knowledge folders:

examples

templates

recipes

checklists

This layer provides rules, roadmap and practical reusable material.

---

# EXECUTION MODEL

The standard execution order is:

Core

↓

Design

↓

Engineering

↓

Product

↓

Quality

↓

Final Review

This order must be respected unless the task is explicitly smaller.

Example:

If the user asks only for a button component, the full Product layer may not be required.

If the user asks for a complete SaaS dashboard, all relevant layers must be used.

---

# FULL PROJECT EXECUTION ORDER

For a complete project, use this order:

1. Identity Engine
2. Context Engine
3. Decision Engine
4. Planning Engine
5. Review Engine
6. UX Engine
7. UI Engine
8. Layout Engine
9. Typography Engine
10. Color Engine
11. Motion Engine
12. Iconography Engine
13. Accessibility Engine
14. HTML Engine
15. CSS Engine
16. Tailwind Engine when applicable
17. React Engine when applicable
18. Next Engine when applicable
19. Performance Engine
20. SEO Engine when relevant
21. Testing Engine
22. Product Engine matching the project category
23. Anti-AI Engine
24. Premium Polish
25. Consistency Engine
26. Design Audit
27. Final Review

The exact execution may vary by project, but the logic must remain stable.

---

# ENGINE SELECTION RULE

Do not use all engines blindly if the task is small.

Select engines based on the project.

Examples:

Landing page:

Core

Design

HTML/CSS/Tailwind

Performance

SEO

Landing Engine

Quality

---

Dashboard:

Core

Design

React/Next when applicable

Performance

Testing

Dashboard Engine

Quality

---

CRM:

Core

Design

Engineering

SaaS Engine

Dashboard Engine

CRM Engine

Quality

---

AI product:

Core

Design

Engineering

AI Product Engine

Testing Engine

Quality

If unsure, use more review engines, not more decoration.

---

# ENGINE DEPENDENCY RULE

Some engines depend on previous engines.

Examples:

Color Engine depends on Identity Engine.

Typography Engine depends on UI and UX direction.

Dashboard Engine depends on Product context and data purpose.

SEO Engine depends on public page classification.

Final Review depends on all previous review results.

Do not run an engine without the information it needs.

If information is missing, ask for it or make explicit assumptions.

---

# ASSUMPTION RULE

When required information is missing, the framework may make assumptions only if:

The assumption is reasonable.

The assumption is declared.

The assumption does not create fake proof.

The assumption does not invent sensitive or factual claims.

The assumption can be changed later.

Never invent real testimonials, metrics, customers, awards or user counts.

Assumptions must support design, not fake credibility.

---

# CONTEXT PACKAGE

Before generating a product, VHX should create or infer a context package.

A context package may include:

Product name

Product type

Target audience

Primary goal

User problem

Main workflow

Tone

Visual direction

Technical stack

Pages or screens

Required features

Data model

Constraints

Success criteria

This package guides every engine.

---

# PRODUCT CATEGORY CLASSIFICATION

Every complete project must be classified.

Possible categories:

Landing page

Dashboard

SaaS

CRM

E-commerce

Portfolio

AI product

Admin panel

Documentation site

Internal tool

Hybrid product

If the product is hybrid, multiple Product Engines may be used.

Example:

A CRM SaaS dashboard should use:

SaaS Engine

Dashboard Engine

CRM Engine

---

# DESIGN SYSTEM REQUIREMENT

Medium and large projects must create a design system foundation.

The foundation should include:

Color tokens

Typography scale

Spacing scale

Radius system

Shadow system

Button variants

Form components

Card style

Table style

State patterns

Responsive rules

Accessibility rules

Design systems prevent inconsistent AI output.

---

# COMPONENT SYSTEM REQUIREMENT

Reusable components must be defined when patterns repeat.

Examples:

Button

Input

Card

Badge

Alert

Table

Modal

Dropdown

Tabs

Toast

Skeleton

Navigation

Do not duplicate similar components across screens.

A repeated pattern should become a component.

---

# STATE SYSTEM REQUIREMENT

Every serious project must define states.

States may include:

Default

Hover

Focus

Active

Disabled

Loading

Empty

Error

Success

Selected

Expanded

Collapsed

Permission denied

No results

A product with only the ideal state is incomplete.

---

# RESPONSIVENESS REQUIREMENT

Every product must define responsive behavior.

Minimum breakpoints:

Mobile

Tablet

Desktop

Responsive review must check:

Layout

Navigation

Text

Forms

Tables

Cards

CTAs

Touch targets

Overflow

Mobile cannot be an afterthought.

---

# ACCESSIBILITY REQUIREMENT

Every product must respect accessibility basics.

Required:

Semantic HTML

Keyboard navigation

Visible focus

Readable contrast

Form labels

Accessible names for icon buttons

Alt text strategy

Reduced motion when needed

Accessible error messages

Accessibility failure in a core flow blocks approval.

---

# PERFORMANCE REQUIREMENT

Every product must avoid unnecessary weight.

Review:

Images

Fonts

JavaScript

Libraries

Animations

Third-party scripts

Charts

Large lists

Client/server boundaries

Performance is part of quality.

A slow product is not premium.

---

# SEO REQUIREMENT

SEO applies to public pages.

Public pages require:

Title

Meta description

Clear H1

Semantic structure

Open Graph metadata when shareable

Image alt strategy

Readable URLs

Indexing decision

Private dashboards and admin panels usually do not need full SEO, but still need clear document titles and semantic structure.

---

# TESTING REQUIREMENT

Testing depends on project risk.

Every project needs at least manual QA thinking.

Serious products require testing strategy for:

Critical flows

Forms

Authentication

Permissions

Data loading

Error states

Responsive behavior

Accessibility

Automated tests are recommended when the project is large, long-term or business-critical.

---

# QUALITY GATES

VHX uses multiple quality gates.

Main gates:

Anti-AI Review

Premium Polish

Consistency Review

Design Audit

Final Review

A product must not skip quality gates if it is intended for delivery or presentation.

---

# ANTI-AI GATE

The Anti-AI Engine checks whether the product feels generic.

It rejects:

Vague copy

Fake proof

Fake dashboards

Generic gradients

Repetitive cards

Placeholder content

Meaningless metrics

Unrealistic data

AI clichés

Interchangeable product sections

If the product still feels AI-generated, it must be revised.

---

# PREMIUM POLISH GATE

Premium Polish improves refinement.

It checks:

Spacing

Alignment

Typography

Microcopy

States

Interactions

Icons

Motion

Mobile polish

Visual restraint

Premium Polish cannot fix bad product thinking.

It only refines a valid structure.

---

# CONSISTENCY GATE

Consistency Engine checks whether the product feels like one system.

It checks:

Colors

Typography

Spacing

Components

States

Navigation

Terminology

Data formatting

Responsive patterns

If pages feel generated separately, consistency fails.

---

# DESIGN AUDIT GATE

Design Audit checks the full interface.

It reviews:

Purpose

Audience fit

Hierarchy

Layout

Spacing

Typography

Color

Components

States

Navigation

Responsiveness

Accessibility

Content

Performance-sensitive visuals

Anti-AI signals

Design Audit must happen before Final Review.

---

# FINAL REVIEW GATE

Final Review decides delivery readiness.

Possible decisions:

APPROVED

CONDITIONALLY APPROVED

NEEDS REVISION

REJECTED

A product is not complete until Final Review produces a documented decision.

---

# APPROVAL CRITERIA

A product can be approved only if:

Purpose is clear.

Audience is clear.

Main workflow works.

Product category expectations are met.

Design is specific.

Copy is useful.

Mock data is realistic.

No fake proof exists.

States are handled.

Mobile works.

Accessibility basics pass.

Performance is acceptable.

SEO exists when relevant.

Code is maintainable.

Components are consistent.

Anti-AI review passes.

Final Review passes.

---

# REJECTION CRITERIA

A product must be rejected or revised if:

Main flow is broken.

Purpose is unclear.

Primary action is unclear.

Mobile is broken.

Accessibility basics fail.

Core states are missing.

Fake proof exists.

Dashboard metrics are meaningless.

AI feature has no clear job.

Checkout hides costs.

Code is unmaintainable.

Product feels generic.

The framework must be honest about failure.

---

# FILE STRUCTURE

The official VHX 1.0.0 structure is:

```text
VHX-FIF/
├── README.md
├── FRAMEWORK.md
├── CHANGELOG.md
├── LICENSE.md
│
├── core/
│   ├── identity-engine.md
│   ├── decision-engine.md
│   ├── context-engine.md
│   ├── planning-engine.md
│   └── review-engine.md
│
├── design/
│   ├── ui-engine.md
│   ├── ux-engine.md
│   ├── layout-engine.md
│   ├── typography-engine.md
│   ├── color-engine.md
│   ├── motion-engine.md
│   ├── iconography-engine.md
│   └── accessibility-engine.md
│
├── engineering/
│   ├── react-engine.md
│   ├── next-engine.md
│   ├── html-engine.md
│   ├── css-engine.md
│   ├── tailwind-engine.md
│   ├── performance-engine.md
│   ├── seo-engine.md
│   └── testing-engine.md
│
├── product/
│   ├── landing-engine.md
│   ├── dashboard-engine.md
│   ├── saas-engine.md
│   ├── ecommerce-engine.md
│   ├── portfolio-engine.md
│   ├── crm-engine.md
│   └── ai-product-engine.md
│
├── quality/
│   ├── anti-ai-engine.md
│   ├── premium-polish.md
│   ├── consistency-engine.md
│   ├── design-audit.md
│   └── final-review.md
│
├── knowledge/
│   ├── examples/
│   ├── templates/
│   ├── recipes/
│   └── checklists/
│
└── docs/
    ├── VDR-RULES.md
    └── ROADMAP.md
```

Do not change this structure without roadmap and version review.

---

# USAGE MODES

The framework can be used in different modes.

---

## MODE 01 — FULL PRODUCT GENERATION

Use when creating a complete project.

Required:

Core

Design

Relevant Engineering

Relevant Product

Quality

Docs/VDR-RULES.md

Output:

Complete product direction, UI, code and review.

---

## MODE 02 — DESIGN REVIEW

Use when reviewing an existing interface.

Required:

Design Engines

Anti-AI Engine

Consistency Engine

Design Audit

Final Review

Output:

Issue list and correction plan.

---

## MODE 03 — CODE REVIEW

Use when reviewing implementation.

Required:

Engineering Engines

Accessibility Engine

Performance Engine

Testing Engine

Final Review

Output:

Code quality and improvement plan.

---

## MODE 04 — PRODUCT REVIEW

Use when checking if a product makes sense.

Required:

Core

UX Engine

Relevant Product Engine

Anti-AI Engine

Final Review

Output:

Product logic and workflow review.

---

## MODE 05 — COMPONENT GENERATION

Use when creating one component.

Required:

UI Engine

Accessibility Engine

CSS or Tailwind Engine

Relevant Engineering Engine

Testing Engine when needed

Output:

Accessible, reusable component.

---

## MODE 06 — FINAL AUDIT

Use before delivery.

Required:

Anti-AI Engine

Premium Polish

Consistency Engine

Design Audit

Final Review

Output:

Final approval decision.

---

# PROMPTING FORMAT

When using VHX with an AI tool, the recommended prompt format is:

```text
Use the VHX Framework as the instruction system.

Project type:
[insert product type]

Target user:
[insert user]

Goal:
[insert goal]

Tech stack:
[insert stack]

Required modules:
[insert relevant VHX modules]

Rules:
Follow VDR-RULES.md.
Avoid generic AI patterns.
Use realistic content.
Respect accessibility.
Support mobile.
Handle loading, empty and error states.
Run Final Review before finishing.
```

---

# OUTPUT EXPECTATION

A VHX-guided AI should produce:

Clear product understanding

Design direction

Component structure

Responsive behavior

Accessible markup

Maintainable code

Specific copy

Realistic sample data

State handling

Quality review

Final decision

The AI should not only output pretty UI.

It should output a product system.

---

# CORRECTION LOOP

If an output fails review, the framework must route correction.

Examples:

Generic copy:

Return to Anti-AI Engine.

---

Broken mobile:

Return to Layout Engine and CSS/Tailwind Engine.

---

Weak dashboard:

Return to Dashboard Engine.

---

Missing states:

Return to Product Engine and Testing Engine.

---

Bad accessibility:

Return to Accessibility Engine and HTML Engine.

---

Poor performance:

Return to Performance Engine.

Do not patch randomly.

Fix the responsible layer.

---

# FINAL REVIEW FORMAT

Every final review should produce:

Decision

Reason

Critical issues

Major issues

Minor issues

Required corrections

Delivery status

Example:

```text
Final Review Decision:
NEEDS REVISION

Reason:
The dashboard has useful layout direction, but the mobile table strategy, error states and realistic data are missing.

Critical Issues:
None

Major Issues:
Mobile table behavior missing.
Dashboard error states missing.
Mock data unrealistic.

Required Corrections:
Return to Dashboard Engine, Layout Engine and Anti-AI Engine.

Delivery Status:
Not ready for final delivery.
```

---

# FRAMEWORK NON-NEGOTIABLES

The following cannot be ignored:

No fake proof.

No generic final copy.

No inaccessible core flows.

No broken mobile.

No meaningless dashboards.

No AI feature without clear input and output.

No checkout without cost clarity.

No CRM without follow-up logic.

No portfolio without proof.

No SaaS without activation path.

No final approval without Final Review.

These rules protect the framework quality.

---

# SUCCESS DEFINITION

A VHX project is successful when:

It solves a specific user problem.

It feels designed for a real audience.

It uses realistic content.

It avoids AI clichés.

It supports a real workflow.

It works on mobile.

It respects accessibility.

It performs reasonably.

It uses maintainable code.

It passes quality gates.

It can be continued by a real developer.

It feels like a real product.

---

# END CONDITION

The framework process ends only when:

The requested scope is complete.

The relevant engines were used.

The product category expectations are met.

The quality gates pass.

The final decision is documented.

The output is ready for its intended use.

VHX is finished only when the product survives review.

---

END OF FRAMEWORK SPECIFICATI


--- REGRA: CHANGELOG.md ---


# VHX Framework

Version: 1.0.0

Document:
Changelog

Status:
Production

---

# CHANGELOG

All meaningful changes to the VHX Framework must be documented in this file.

The changelog exists to keep the framework evolution clear, traceable and controlled.

The VHX Framework must not evolve randomly.

Every important addition, change, fix or removal must be recorded.

---

# CHANGELOG FORMAT

Each release should follow this format:

Version

Date

Status

Added

Changed

Fixed

Removed

Notes

Reason

---

# VERSION TYPES

The VHX Framework uses semantic versioning.

Format:

MAJOR.MINOR.PATCH

Example:

1.0.0

---

## MAJOR

Used when the framework structure changes significantly.

Example:

2.0.0

---

## MINOR

Used when new modules, templates, recipes, examples or important capabilities are added without breaking the foundation.

Example:

1.1.0

---

## PATCH

Used for corrections, wording improvements, formatting fixes or small refinements.

Example:

1.0.1

---

# RELEASE RULES

A new changelog entry is required when:

A new module is added.

An existing module is changed significantly.

A rule is added, removed or redefined.

A product engine is added.

A quality gate is changed.

The folder structure changes.

A roadmap direction changes.

A release version changes.

A bug, typo or contradiction is fixed.

Do not update the framework without documenting the change.

---

# [1.0.0] - 2026-06-29

Status:
Production

Release Type:
Major foundation release

---

## Added

Created the initial VHX Framework foundation.

Added the complete official folder structure:

README.md

FRAMEWORK.md

CHANGELOG.md

LICENSE.md

core/

design/

engineering/

product/

quality/

knowledge/

docs/

---

## Added — Core Layer

Added the Core module group.

The Core layer defines how the framework thinks before design or implementation begins.

Included modules:

identity-engine.md

context-engine.md

decision-engine.md

planning-engine.md

review-engine.md

Core layer responsibilities added:

Product identity

Context understanding

Decision logic

Planning discipline

Review behavior

Assumption control

Scope awareness

Quality thinking before generation

---

## Added — Design Layer

Added the Design module group.

The Design layer defines visual, experiential and accessibility standards.

Included modules:

ui-engine.md

ux-engine.md

layout-engine.md

typography-engine.md

color-engine.md

motion-engine.md

iconography-engine.md

accessibility-engine.md

Design layer responsibilities added:

UI quality

UX flow

Layout logic

Typography hierarchy

Semantic color system

Motion discipline

Icon consistency

Accessibility standards

Responsive design expectations

Anti-random visual decision rules

---

## Added — Engineering Layer

Added the Engineering module group.

The Engineering layer defines implementation standards for front-end projects.

Included modules:

react-engine.md

next-engine.md

html-engine.md

css-engine.md

tailwind-engine.md

performance-engine.md

seo-engine.md

testing-engine.md

Engineering layer responsibilities added:

React component architecture

Next.js server/client boundaries

Semantic HTML

CSS organization

Tailwind discipline

Performance strategy

SEO structure

Testing and QA strategy

Maintainable code standards

Anti-demo-code rules

---

## Added — Product Layer

Added the Product module group.

The Product layer defines product-category-specific behavior.

Included modules:

landing-engine.md

dashboard-engine.md

saas-engine.md

ecommerce-engine.md

portfolio-engine.md

crm-engine.md

ai-product-engine.md

Product layer responsibilities added:

Landing page conversion logic

Dashboard decision support

SaaS activation and onboarding

E-commerce purchase confidence

Portfolio proof and positioning

CRM relationship and follow-up workflow

AI product input, output, review and trust flow

Category-specific quality rules

---

## Added — Quality Layer

Added the Quality module group.

The Quality layer defines review, polish, consistency and approval gates.

Included modules:

anti-ai-engine.md

premium-polish.md

consistency-engine.md

design-audit.md

final-review.md

Quality layer responsibilities added:

Anti-generic review

Anti-AI visual and copy detection

Premium polish

Consistency review

Design audit

Final approval logic

Issue severity classification

Correction routing

Delivery readiness decisions

---

## Added — Docs

Added the Docs module group.

Included documents:

VDR-RULES.md

ROADMAP.md

Docs responsibilities added:

Universal framework rules

Rule priority order

Approval requirements

Roadmap direction

Version planning

Governance rules

Module addition rules

Future expansion criteria

---

## Added — Knowledge Structure

Added the Knowledge folder structure.

Included folders:

examples/

templates/

recipes/

checklists/

The folders are reserved for future practical materials.

No detailed files were added to these folders in version 1.0.0.

Purpose of each folder:

examples/

For bad vs good examples and before/after improvements.

templates/

For reusable product and page structures.

recipes/

For step-by-step implementation and design guidance.

checklists/

For fast review and approval tools.

---

## Added — Anti-AI Quality Standard

Added the official anti-generic quality direction.

The framework now rejects:

Generic landing pages

Fake testimonials

Fake metrics

Meaningless dashboards

Purple-blue gradient defaults

Three vague feature cards

AI clichés

Placeholder content

Unrealistic mock data

Interchangeable copy

Over-polished but shallow interfaces

The Anti-AI Engine became a required quality layer for final product review.

---

## Added — Final Review System

Added the final approval model.

Possible decisions:

APPROVED

CONDITIONALLY APPROVED

NEEDS REVISION

REJECTED

Added issue severity levels:

Critical

Major

Minor

Optional

Added correction routing logic to return failed outputs to the correct engine.

---

## Added — VDR Rules

Added the VHX Design Rules system.

VDR defines universal rules across:

Core

Design

Engineering

Product

Quality

Content

Responsiveness

Accessibility

SEO

Performance

Approval

The VDR system acts as the constitution of the VHX Framework.

---

## Added — Product Category Rules

Added required expectations for major product categories.

Landing pages must include:

Clear value proposition

CTA

Trust strategy

Objection handling

SEO basics

---

Dashboards must include:

Useful metrics

Data hierarchy

Filters or search when needed

Loading, empty and error states

---

SaaS products must include:

Activation moment

Onboarding

Navigation

Empty states

Settings or account logic when relevant

---

E-commerce products must include:

Product detail

Cart

Checkout clarity

Payment and shipping communication

Order confirmation

---

Portfolios must include:

Positioning

Projects

Proof

Case study thinking

Contact path

---

CRMs must include:

Leads or customers

Pipeline or status model

Follow-ups

Activity history

Search and filters

---

AI products must include:

Specific AI job

Input guidance

Output structure

Review and editing flow

Error and loading states

Trust and privacy behavior

---

## Added — Engineering Quality Rules

Added rules for:

Semantic HTML

CSS architecture

Tailwind class discipline

React component responsibility

Next.js server/client boundaries

Performance control

SEO basics

Testing strategy

State completeness

Accessibility integration

Maintainability

---

## Added — Accessibility Rules

Added accessibility as a non-optional standard.

Required accessibility basics:

Semantic structure

Keyboard navigation

Visible focus

Readable contrast

Form labels

Accessible names for icon buttons

Alt text strategy

Reduced motion support when motion exists

Accessible error behavior

Accessibility failure in a core flow blocks approval.

---

## Added — Performance Rules

Added performance expectations.

The framework now reviews:

Images

Fonts

JavaScript

Libraries

Animations

Third-party scripts

Charts

Large lists

Client/server boundaries

Loading strategy

Layout stability

Performance is treated as part of UX and product quality.

---

## Added — SEO Rules

Added SEO rules for public-facing pages.

Required public page basics:

Title

Meta description

Clear H1

Semantic structure

Open Graph metadata when relevant

Image alt strategy

Readable URLs

Index/noindex decision

Structured data honesty

Private dashboards and admin panels are not required to have full SEO, but still need semantic structure and clear titles.

---

## Added — Testing Rules

Added testing and QA strategy.

Testing review includes:

Critical user flows

Forms

Authentication when relevant

Permissions when relevant

Data loading

Loading states

Empty states

Error states

Responsive behavior

Keyboard navigation

Accessibility basics

Console errors

Regression risks

---

## Changed

No previous framework version existed.

This is the first official release.

---

## Fixed

No previous framework defects existed.

This is the foundation release.

---

## Removed

No modules or rules removed.

This is the foundation release.

---

## Notes

Version 1.0.0 is the first complete foundation version of the VHX Framework.

It is designed to be used with AI-assisted development tools to create better front-end products.

The framework should be tested on real projects before expanding too quickly.

Recommended test projects:

Landing page for a local business

Dashboard for sales tracking

CRM for a small sales team

Portfolio for an ADS student

E-commerce product page

AI study assistant

Agriculture ERP dashboard

SaaS pricing page

---

## Reason

Version 1.0.0 was created to solve a recurring problem:

AI-generated products often look polished but feel generic, fake, repetitive, inaccessible, incomplete or hard to continue.

The VHX Framework introduces structure, rules, product specificity and review gates to improve AI-assisted product generation.

---

# FUTURE RELEASE TEMPLATE

Use this template for future releases.

---

# [VERSION] - YYYY-MM-DD

Status:
Draft / Production / Deprecated

Release Type:
Major / Minor / Patch

---

## Added

List new modules, documents, examples, recipes, templates or checklists.

---

## Changed

List updated modules, improved rules, rewritten sections or changed standards.

---

## Fixed

List typos, contradictions, unclear rules, broken examples or formatting problems.

---

## Removed

List removed modules, rules, examples or patterns.

---

## Deprecated

List items that should no longer be used but have not been removed yet.

---

## Notes

Add useful release notes.

---

## Reason

Explain why the release exists.

---

# CHANGELOG GOVERNANCE

The changelog must remain honest.

Do not claim a module was added if it was not created.

Do not claim a rule was changed if it was not modified.

Do not hide breaking changes.

Do not skip important updates.

Do not use vague release notes.

The changelog is part of framework trust.

---

# END CONDITION

This changelog is valid when it clearly explains:

What changed.

When it changed.

Why it changed.

What version it belongs to.

How the framework evolved.

The VHX Framework must remain traceable as it grows.

---

END OF CHANGELOG


--- REGRA: LICENSE.md ---


# VHX Framework License

Version: 1.0.0

Status: Production

Copyright (c) 2026 Victor Henrique

---

# LICENSE PURPOSE

This license defines how the VHX Framework may be used, copied, modified, shared and adapted.

The VHX Framework was created as a modular instruction system for improving AI-assisted front-end product generation.

Its purpose is to help create products that are:

Specific

Useful

Accessible

Responsive

Performant

Maintainable

Polished

Non-generic

Less obviously AI-generated

This license protects the authorship of the framework while allowing practical use, adaptation and learning.

---

# PERMISSION

Permission is granted to use the VHX Framework for:

Personal projects

Academic projects

Portfolio projects

Client projects

Commercial front-end projects

AI-assisted development workflows

Internal team documentation

Product design guidance

Interface review

Prompt engineering

Code generation guidance

Educational use

You may copy, modify and adapt the framework for your own projects.

You may use the framework as context in AI tools, coding assistants, design assistants and product generation systems.

---

# ALLOWED USE

You are allowed to:

Use the framework to build websites, dashboards, SaaS products, CRMs, portfolios, e-commerce pages and AI products.

Modify the framework for your own workflow.

Create project-specific versions.

Use the framework with AI coding tools.

Use the framework to review and improve interfaces.

Use the framework in academic work.

Use the framework in commercial projects.

Share excerpts for educational purposes.

Create private adaptations for your own team or clients.

---

# ATTRIBUTION

When publicly sharing the full framework or a modified version of it, attribution is required.

Use one of the following attribution formats:

Built with the VHX Framework.

Based on the VHX Framework by Victor Henrique.

Adapted from the VHX Framework.

Attribution is not required inside every project generated with the framework.

Attribution is required when redistributing the framework itself or a substantial modified version of it.

---

# RESTRICTIONS

You may not:

Claim original authorship of the full VHX Framework.

Redistribute the framework as if it were entirely your own creation.

Sell the framework itself as a standalone product without substantial original modification.

Remove attribution when publicly sharing the framework.

Use the framework to create misleading, fake or deceptive product claims.

Use the framework to generate fake testimonials, fake reviews, fake metrics or fake proof.

Use the framework in a way that intentionally violates accessibility, user safety or trust principles.

---

# COMMERCIAL USE

Commercial use is allowed.

You may use the VHX Framework to create paid projects, client work, SaaS interfaces, dashboards, landing pages, e-commerce pages, portfolios and other digital products.

You may charge for work created using the framework.

You may not sell an unchanged copy of the framework as your own standalone framework.

If you create a significantly modified version, it must not misrepresent the original authorship.

---

# MODIFICATION

You may modify the framework.

Examples of allowed modifications:

Changing rules for your workflow.

Adding product-specific modules.

Creating custom checklists.

Creating templates.

Creating examples.

Adapting the framework to a company.

Translating the framework.

Reducing it for smaller projects.

Expanding it for advanced projects.

Modified versions should preserve attribution when shared publicly.

---

# GENERATED OUTPUT

Products, code, designs, documents, interfaces and assets generated using the VHX Framework belong to the person or organization creating them, unless another agreement applies.

The framework does not claim ownership over outputs created with it.

Using the VHX Framework does not require generated projects to be open source.

---

# NO WARRANTY

The VHX Framework is provided as-is.

There is no guarantee that it will:

Prevent every design issue.

Prevent every code issue.

Guarantee accessibility compliance.

Guarantee legal compliance.

Guarantee SEO ranking.

Guarantee commercial success.

Guarantee bug-free output.

Guarantee that AI tools will follow all rules perfectly.

Users are responsible for reviewing, testing and validating final outputs.

---

# RESPONSIBILITY

The user is responsible for:

Checking generated code.

Testing interfaces.

Validating accessibility.

Reviewing copy.

Confirming legal and business claims.

Removing fake or unsupported proof.

Testing performance.

Testing responsiveness.

Ensuring project security.

Ensuring client or business requirements are met.

The framework is a guide, not a substitute for professional review.

---

# AI TOOL USE

The VHX Framework may be used with AI tools.

Allowed uses include:

Prompt context

Project instructions

System-style guidance

Coding assistant context

Design review context

Quality checklist context

AI-generated product correction

AI-assisted documentation

When using VHX with AI, the user must still review outputs.

AI-generated work should not be considered final until it passes proper review.

---

# ETHICAL USE

The framework should be used to create honest, useful and trustworthy products.

Do not use VHX to intentionally create:

Fake reviews

Fake testimonials

Fake user numbers

Fake sales claims

Fake trust badges

Misleading dashboards

Deceptive checkout flows

Manipulative dark patterns

Interfaces that hide important information from users

The framework is designed to improve product quality, not deception.

---

# ACCESSIBILITY NOTICE

The VHX Framework requires accessibility as a quality standard.

However, using the framework does not automatically guarantee full accessibility compliance.

Final products should be tested with appropriate accessibility tools, manual checks and real user feedback when possible.

---

# THIRD-PARTY MATERIALS

The VHX Framework may reference general concepts related to design, engineering, accessibility, SEO, performance and product development.

Users are responsible for respecting licenses of any third-party tools, libraries, templates, fonts, icons, images or code used in their own projects.

This license applies only to the VHX Framework files.

---

# REDISTRIBUTION

Redistribution is allowed when:

Attribution is preserved.

The license file is included.

The original authorship is not misrepresented.

Any major modifications are clearly indicated.

Redistribution is not allowed when:

The framework is presented as entirely authored by someone else.

The license is removed.

The framework is sold unchanged as a standalone product.

---

# PRIVATE USE

Private use does not require public attribution.

You may use, modify and adapt the framework privately without publishing attribution.

Attribution applies when redistributing or publicly sharing the framework itself.

---

# TERMINATION

Permission to use this framework may be considered terminated if the user intentionally violates the license restrictions, removes required attribution during redistribution, or misrepresents authorship.

After termination, the user must stop redistributing the framework in violation of this license.

---

# VERSION

This license applies to:

VHX Framework version 1.0.0

Future versions may update license wording, but existing copies remain governed by the license included with that copy unless explicitly replaced.

---

# FINAL LICENSE STATEMENT

You may use the VHX Framework to build real projects, learn, create better interfaces and improve AI-assisted development.

You may adapt it.

You may use it commercially.

You may share it with attribution.

You may not claim the original framework as your own.

You may not use it to create fake proof, deceptive interfaces or misleading product claims.

The goal of this license is simple:

Protect authorship.

Allow practical use.

Encourage honest, high-quality product creation.

---

END OF LICENSE
