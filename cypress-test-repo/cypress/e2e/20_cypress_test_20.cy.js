/**
 * 20_cypress_test_20.cy.js
 * Cypress Test 20: E2E testing example
 */

describe('Cypress Test 20', () => {
  it('should run test 20 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 20 completed')
  })
})
