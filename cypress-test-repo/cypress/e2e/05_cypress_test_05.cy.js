/**
 * 05_cypress_test_05.cy.js
 * Cypress Test 05: E2E testing example
 */

describe('Cypress Test 05', () => {
  it('should run test 05 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 05 completed')
  })
})
