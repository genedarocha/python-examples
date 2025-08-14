/**
 * 13_cypress_test_13.cy.js
 * Cypress Test 13: E2E testing example
 */

describe('Cypress Test 13', () => {
  it('should run test 13 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 13 completed')
  })
})
