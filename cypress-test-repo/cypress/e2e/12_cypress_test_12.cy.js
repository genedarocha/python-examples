/**
 * 12_cypress_test_12.cy.js
 * Cypress Test 12: E2E testing example
 */

describe('Cypress Test 12', () => {
  it('should run test 12 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 12 completed')
  })
})
