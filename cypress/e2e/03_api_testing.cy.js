/**
 * 03_api_testing.cy.js
 * Intermediate example: API testing with Cypress
 */

describe('API Testing with Cypress', () => {
  const baseUrl = 'https://jsonplaceholder.typicode.com'

  it('should test GET request', () => {
    cy.request('GET', `${baseUrl}/posts/1`).then((response) => {
      expect(response.status).to.eq(200)
      expect(response.body).to.have.property('id', 1)
      expect(response.body).to.have.property('title')
      expect(response.body).to.have.property('body')
      expect(response.body).to.have.property('userId')
      
      cy.log('GET request successful')
      cy.log(`Post title: ${response.body.title}`)
    })
  })

  it('should test POST request', () => {
    const newPost = {
      title: 'Test Post from Cypress',
      body: 'This is a test post created using Cypress API testing',
      userId: 1
    }

    cy.request('POST', `${baseUrl}/posts`, newPost).then((response) => {
      expect(response.status).to.eq(201)
      expect(response.body).to.have.property('id')
      expect(response.body.title).to.eq(newPost.title)
      expect(response.body.body).to.eq(newPost.body)
      expect(response.body.userId).to.eq(newPost.userId)
      
      cy.log('POST request successful')
      cy.log(`Created post ID: ${response.body.id}`)
    })
  })

  it('should test PUT request', () => {
    const updatedPost = {
      id: 1,
      title: 'Updated Test Post',
      body: 'This post has been updated via Cypress',
      userId: 1
    }

    cy.request('PUT', `${baseUrl}/posts/1`, updatedPost).then((response) => {
      expect(response.status).to.eq(200)
      expect(response.body.title).to.eq(updatedPost.title)
      expect(response.body.body).to.eq(updatedPost.body)
      
      cy.log('PUT request successful')
    })
  })

  it('should test DELETE request', () => {
    cy.request('DELETE', `${baseUrl}/posts/1`).then((response) => {
      expect(response.status).to.eq(200)
      
      cy.log('DELETE request successful')
    })
  })

  it('should handle API error responses', () => {
    cy.request({
      method: 'GET',
      url: `${baseUrl}/posts/999999`,
      failOnStatusCode: false
    }).then((response) => {
      expect(response.status).to.eq(404)
      
      cy.log('Error handling test passed')
    })
  })

  it('should test multiple API calls in sequence', () => {
    // Get all posts
    cy.request('GET', `${baseUrl}/posts`).then((response) => {
      expect(response.status).to.eq(200)
      expect(response.body).to.have.length.greaterThan(0)
      
      const firstPostId = response.body[0].id
      
      // Get specific post
      cy.request('GET', `${baseUrl}/posts/${firstPostId}`).then((postResponse) => {
        expect(postResponse.status).to.eq(200)
        expect(postResponse.body.id).to.eq(firstPostId)
        
        // Get comments for the post
        cy.request('GET', `${baseUrl}/posts/${firstPostId}/comments`).then((commentsResponse) => {
          expect(commentsResponse.status).to.eq(200)
          expect(commentsResponse.body).to.be.an('array')
          
          cy.log(`Post ${firstPostId} has ${commentsResponse.body.length} comments`)
        })
      })
    })
  })
}) 