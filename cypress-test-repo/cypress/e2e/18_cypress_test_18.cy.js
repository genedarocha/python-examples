/**
 * 18_cypress_test_18.cy.js
 * Cypress Test 18: E2E testing example
 */

describe('Cypress Test 18', () => {
  it('should run test 18 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 18 completed')
  })
})
