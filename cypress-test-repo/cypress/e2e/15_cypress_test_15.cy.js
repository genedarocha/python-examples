/**
 * 15_cypress_test_15.cy.js
 * Cypress Test 15: E2E testing example
 */

describe('Cypress Test 15', () => {
  it('should run test 15 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 15 completed')
  })
})
