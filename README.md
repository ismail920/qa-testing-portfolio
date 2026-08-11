# QA Testing Portfolio Project

A small QA portfolio project demonstrating manual testing, test case design, bug reporting, and UI automation.

## Application Under Test

https://www.saucedemo.com/

## Skills Demonstrated

- Manual Testing
- Test Case Design
- Functional Testing
- Positive and Negative Testing
- Regression Testing
- Bug Reporting
- UI Automation with Playwright + javascript
- QA Documentation
- Test Execution
- Debugging

## Demo Credentials

Username: standard_user  
Password: secret_sauce

## Automated Test Cases

- Valid Login
- Invalid Password
- Add Product to Cart
- Remove Product from Cart

## Test Results

*4 automated tests passed successfully.*

Running 4 tests using 1 worker

  ✓  1 automation\tests\saucedemo.spec.js:5:1 › Valid login (2.8s)
  ✓  2 automation\tests\saucedemo.spec.js:16:1 › Invalid password (1.7s)
  ✓  3 automation\tests\saucedemo.spec.js:26:1 › Add product to cart (2.7s)
  ✓  4 automation\tests\saucedemo.spec.js:38:1 › Remove product from cart (2.4s)

  4 passed (23.8s)


## Run Automation

```bash
npm install
npx playwright install
npx playwright test
