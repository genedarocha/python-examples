/**
 * 06_cypress_test_06.cy.js
 * Cypress Test 06: E2E testing example
 */

describe('Cypress Test 06', () => {
  it('should run test 06 successfully', () => {
    cy.visit('https://www.google.com')
    cy.title().should('include', 'Google')
    cy.get('input[name="q"]').should('be.visible')
    cy.log('✓ Cypress Test 06 completed')
  })
})
