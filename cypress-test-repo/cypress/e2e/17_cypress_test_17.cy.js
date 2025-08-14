/**
 * 17_cypress_test_17.cy.js
 * Cypress Test 17: E2E testing example
 */

describe('Cypress Test 17', () => {
  it('should run test 17 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 17 completed')
  })
})
