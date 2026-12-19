<a name="top"></a>
<div align="center">

<img width="100%" src="./assets/night-shift.svg" alt="Youssef Ahmed — .NET Backend Developer, Cairo, Egypt" />

**Open to remote work and relocation**

[**Portfolio ↗**](https://uosefahmed22.github.io/)　·　[**LinkedIn ↗**](https://www.linkedin.com/in/youssef-ahmed-eg/)　·　[**Email me**](mailto:uosefahmed0022@gmail.com)

[Experience](#experience)　/　[Projects](#projects)　/　[Stack](#stack)　/　[Activity](#activity)　/　[Education](#education)

</div>

<img width="100%" src="./assets/terminal.svg" alt="Illustrated API request from client to server and SQL Database" />

I build ASP.NET Core APIs for hospital software at **KHABEER Group**. Before that, I built a fashion reservation system for an Egyptian client and a volunteer platform for a Saudi client.

<details>
<summary><b>How I approach a backend problem</b> · Example from healthcare</summary>

A reservation list needs a page of results and a total count. Loading every matching record into memory makes both operations more expensive as the list grows.

I moved counting and pagination to SQL Server, used ID-based subqueries to avoid duplicate rows, and loaded related data in batches to avoid a query per record.

</details>

## Experience

<img width="100%" src="./assets/timeline.svg" alt="My path from GazlVolunteer to Burgandy Store and KHABEER Group" />

**KHABEER Group** · .NET Backend Developer<br>
October 2026 – Present

I work on a multi-tenant hospital information system. I built the Nutrition Plan module from the EF Core data model through the REST endpoints.

<details>
<summary>Explore the implementation</summary>

- **Business rules** — Account-specific codes, activation and expiry dates, and calorie validation.
- **Diagnostics** — Structured Serilog logs and correlation IDs to trace requests across log entries.
- **API compatibility** — Arabic and English validation messages while preserving existing response contracts.

</details>

**Burgandy Store** · Freelance .NET Developer<br>
April – September 2026

I delivered the reservation API and MVC admin dashboard, then integrated the Angular storefront. Customers can track reservations without creating an account.

[Source code](https://github.com/uosefahmed22/Burgandy) · [Explore the storefront ↗](https://burgandystore.pages.dev/)

**GazlVolunteer** · Freelance .NET Backend Developer<br>
April – November 2024

I worked in a four-person team and deployed the backend for a Saudi volunteer platform. I implemented volunteer and association workflows, role-based access, account recovery and notifications.

[Source code](https://github.com/uosefahmed22/GazlVolunteer)

## Projects

<img width="100%" src="./assets/tawazon.svg" alt="Tawazon · Nutrition and fitness" />

An Arabic app for tracking meals, exercise and progress. The meal builder guides users through food choices to estimate a meal.

<details>
<summary><b>Follow a meal estimate through the API</b></summary>

~~~http
GET  /api/v1/meal-builder/categories
GET  /api/v1/meal-builder/categories/{categoryKey}
POST /api/v1/meal-builder/estimate
~~~

The client requests a category and its questions. The authenticated endpoint maps the answers and quantities into a service input. The meal builder service calculates the estimate and the controller returns the result.

**Built with** ASP.NET Core · EF Core · Angular

</details>

<img width="100%" src="./assets/zad.svg" alt="ZadElealm · Arabic learning platform" />

Students can follow courses, take timed assessments and download PDF certificates. The server scores submissions and tracks progress.

[Browse source](https://github.com/uosefahmed22/ZadElealm)

<details>
<summary>Explore architecture and testing</summary>

- **Application** — Onion Architecture with CQRS and MediatR.
- **Access** — JWT authentication, OTP verification and rate limiting.
- **Delivery** — Angular student app, MVC administration and QuestPDF certificates.
- **Testing** — Backend unit and integration tests with xUnit.

</details>

<img width="100%" src="./assets/gym.svg" alt="Gym Management API" />

An ASP.NET Core API for memberships, classes, attendance, workouts and nutrition plans.

[Browse source](https://github.com/uosefahmed22/GymMangamentSystem)

<details>
<summary>Explore access control and reliability</summary>

ASP.NET Core Identity handles accounts. Role-based permissions control access, refresh tokens support session renewal, and OTPs support account recovery. Centralized error handling keeps responses consistent across endpoints.

</details>

<details>
<summary><b>More projects</b> · DailyTracker and BNS360</summary>

#### DailyTracker

A personal planner with independent study queues. Each track opens its oldest incomplete assignment. Finishing one advances that track without changing the original assignment dates.

#### BNS360

My Computer Science graduation project, graded **Excellent**. I worked on the ASP.NET Core backend for discovering local businesses and craftspeople in a four-person team.

[Browse BNS360](https://github.com/uosefahmed22/BNS360)

</details>

## Stack

<img width="100%" src="./assets/stack.svg" alt="C#, .NET, EF Core, SQL Server, xUnit, Docker, Git, Angular, Redis and SignalR" />

| Area | Technologies |
| --- | --- |
| Backend | C#, .NET 8/10, ASP.NET Core Web API, MVC |
| Data | EF Core, LINQ, SQL Server, T-SQL |
| Security and testing | Identity, JWT, RBAC, xUnit, Moq |
| Delivery | Docker, GitHub Actions, Azure DevOps |
| Frontend integration | Angular, TypeScript |

<details>
<summary>More tools and patterns</summary>

- **Performance** — Query optimization, Redis, HybridCache, in-memory caching
- **Messaging and real-time updates** — MassTransit, RabbitMQ, SignalR
- **Architecture** — CQRS, MediatR, Repository, Unit of Work, Specification
- **Diagnostics and API documentation** — Serilog, Swagger, OpenAPI

</details>

## Activity

[Explore my public repositories ↗](https://github.com/uosefahmed22?tab=repositories)

![Contribution snake](https://raw.githubusercontent.com/uosefahmed22/uosefahmed22/profile-activity/snake.svg)

[![GitHub contribution streak](https://streak-stats.demolab.com?user=uosefahmed22&theme=tokyonight&hide_border=true)](https://github.com/uosefahmed22#js-contribution-activity)

## Education

**B.Sc. in Computer Science** · Beni Suef University · 2020–2024 · Very Good

<details>
<summary>Training · ITI and Metigator</summary>

- **ITI** — .NET Backend Developer Track · 120 hours · 2023
- **Metigator** — Mastering ASP.NET Core · 38 hours · 2026

</details>

---

<div align="center">

<img width="100%" src="./assets/footer.svg" alt="Thanks for stopping by!" />

**Have a .NET role or a project in mind?**

[Email me](mailto:uosefahmed0022@gmail.com) · [Connect on LinkedIn](https://www.linkedin.com/in/youssef-ahmed-eg/) · [Back to top ↑](#top)

</div>
