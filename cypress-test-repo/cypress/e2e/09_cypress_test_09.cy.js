/**
 * 09_cypress_test_09.cy.js
 * Cypress Test 09: E2E testing example
 */

describe('Cypress Test 09', () => {
  it('should run test 09 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 09 completed')
  })
})
