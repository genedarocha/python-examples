/**
 * 10_cypress_test_10.cy.js
 * Cypress Test 10: E2E testing example
 */

describe('Cypress Test 10', () => {
  it('should run test 10 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 10 completed')
  })
})
