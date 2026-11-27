# Reed Coverage

A synthetic equipment pool quotes reuse credits before a settlement.
Its existing smoke tests pass; the policy needs boundary coverage before
the rate table can roll out.

## Contract

- A local return pays no handling fee. A remote return pays 120 cents,
  waived for four or more units.
- Partners earn 20 percent. Standard customers earn 10 percent. Grant
  customers earn 30 percent.
- The credit cap is 500 cents. The capped flag answers whether the raw
  credit was actually reduced. A raw credit of exactly 500 is not capped.
- An approved grant reverses a remote handling fee. A pending grant still
  pays the ordinary handling fee.
- Invalid quantities, regions or tiers must be rejected.
