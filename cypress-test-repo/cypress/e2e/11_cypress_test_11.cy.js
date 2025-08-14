/**
 * 11_cypress_test_11.cy.js
 * Cypress Test 11: E2E testing example
 */

describe('Cypress Test 11', () => {
  it('should run test 11 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 11 completed')
  })
})
