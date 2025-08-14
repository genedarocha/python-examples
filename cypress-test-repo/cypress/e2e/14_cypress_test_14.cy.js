/**
 * 14_cypress_test_14.cy.js
 * Cypress Test 14: E2E testing example
 */

describe('Cypress Test 14', () => {
  it('should run test 14 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 14 completed')
  })
})
