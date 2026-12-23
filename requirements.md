# Group lunch orders

A student may leave after a group has agreed to order lunch. For example, removing a SAR 30 meal from SAR 120 leaves SAR 90. The goal is zero orders marked ready below the SAR 100 minimum.

## Acceptance criteria

1. As an organizer, I want to check eligibility before ordering. Given six people and SAR 100 of food, when I check the order, then it is ready. A seventh person makes it ineligible.
2. As a participant, I want to know my delivery share. Given four people and a SAR 12 fee, when the fee is split, then each pays SAR 3.
3. As an organizer, I want to avoid an invalid order after a departure. Given meals costing SAR 50, 40 and 30, when member 3 leaves, then the order goes on hold and reports the SAR 10 shortfall. Delivery fees do not count toward the minimum.

Show the updated status within two seconds of the change and display monetary amounts to two decimal places.
