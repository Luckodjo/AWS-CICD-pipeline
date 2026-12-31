# Restaurant online ordering on AWS

A restaurant website where customers view the menu, build an order, choose
pickup or delivery, and pay online. It runs in containers on AWS, is built with
Terraform, and deploys automatically from this repository.

**Status:** planning complete. Build starts January 4, 2027.

## Goal for week 6

- Customers can view the menu, build an order, and pay in Stripe **test mode**.
- Customers can choose pickup, or delivery by the restaurant's own staff.
- Staff can log in to view and update orders.
- A Git push deploys the site with no manual steps.
- The site passes a load test of 50 orders an hour.
- The whole system can be destroyed and rebuilt from code.

Real payments come after week 6, once the site is safe to launch.

## Technology

| Part | Choice |
|---|---|
| Website | Python and Flask |
| Database | PostgreSQL (Amazon RDS) |
| Payments | Stripe hosted checkout, in test mode |
| Packaging | Docker and Amazon ECR |
| Hosting | Amazon ECS behind a load balancer, in `us-east-2` |
| Infrastructure | Terraform |
| Deployment | GitHub Actions |

## Sequence

| Week | Dates (2027) | Focus | Result |
|---|---|---|---|
| 1 | Jan 4 to 10 | Foundations | Menu page runs in Docker; Terraform creates the billing alert, network and ECR |
| 2 | Jan 11 to 17 | Live on AWS | Public page behind a load balancer, deployed by a Git push |
| 3 | Jan 18 to 24 | Menu and cart | Menu comes from the database; customers can build a cart |
| 4 | Jan 25 to 31 | Orders and payment | Pickup order paid in Stripe test mode |
| 5 | Feb 1 to 7 | Delivery and staff | Delivery area and fee; staff login and order screen |
| 6 | Feb 8 to 14 | Prove it | Load test, monitoring, alerts, and a full rebuild from code |

**Week 4 checkpoint:** if the project is behind, delivery moves to after week 6.

**Week 6:** do the long AWS session by Wednesday, February 10, before the
Valentine's Day weekend.

## Rules

1. Don't start a new week until the current [milestone](docs/milestones.md) is passed. The dates can move.
2. Shut down AWS resources after every session.
3. Never commit passwords, access keys or Terraform state files.
4. Put new ideas in [the later list](docs/later.md), then return to the week's work.
