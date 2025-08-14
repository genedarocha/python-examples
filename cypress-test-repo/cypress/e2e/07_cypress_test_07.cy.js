/**
 * 07_cypress_test_07.cy.js
 * Cypress Test 07: E2E testing example
 */

describe('Cypress Test 07', () => {
  it('should run test 07 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 07 completed')
  })
})
