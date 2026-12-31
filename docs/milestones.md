# Weekly milestones

To pass a week: **show** it working, **explain** it without notes or AI, **fix**
a fault someone else introduced, and **write** a small piece of code from a
blank file. If a week isn't passed, stay on it. If one extra week isn't enough,
make the task smaller.

## Week 1: Foundations (Jan 2 to 10)

- [ ] **Show:** the menu page runs in Docker. `terraform apply` builds the billing alert, network and ECR, and `terraform destroy` removes them.
- [ ] **Explain:** each line of the Dockerfile, and public vs private subnets.
- [ ] **Fix:** the container is running but the page won't open locally.
- [ ] **Write:** a Flask app with one page, from a blank file.

## Week 2: Live on AWS (Jan 11 to 17)

- [ ] **Show:** a Git push changes the live page with no manual steps.
- [ ] **Explain:** a request's path from browser to container, and how GitHub gets AWS access without stored keys.
- [ ] **Fix:** the public page times out.
- [ ] **Write:** a health check page and a test for it.

## Week 3: Menu and cart (Jan 18 to 24)

- [ ] **Show:** a dish added to the database appears on the menu, and the cart total is correct.
- [ ] **Explain:** how the page gets the menu, and why prices are checked on the server.
- [ ] **Fix:** the app can't connect to the database.
- [ ] **Write:** a function that calculates a cart total.

## Week 4: Orders and payment (Jan 25 to 31)

- [ ] **Show:** a pickup order is paid in Stripe test mode and saved as paid. A declined card is not.
- [ ] **Explain:** how the site knows a payment really succeeded.
- [ ] **Fix:** a customer paid, but the order still says unpaid.
- [ ] **Write:** a form that checks a customer's name and phone number.
- [ ] **Checkpoint:** on track? If not, move delivery to [the later list](later.md).

## Week 5: Delivery and staff (Feb 1 to 7)

- [ ] **Show:** an address outside the delivery area is refused. Staff log in and update an order.
- [ ] **Explain:** how the staff page keeps strangers out.
- [ ] **Fix:** the delivery fee or total is wrong.
- [ ] **Write:** a function that checks whether a ZIP code is in the delivery area.

## Week 6: Prove it (Feb 8 to 14)

- [ ] **Show:** the site passes a load test of 50 orders an hour, then is destroyed and rebuilt from code.
- [ ] **Explain:** the whole system, in five minutes, to a non-technical business owner.
- [ ] **Fix:** an alert fires; find the cause.
- [ ] **Write:** a small script that checks the site is up.
