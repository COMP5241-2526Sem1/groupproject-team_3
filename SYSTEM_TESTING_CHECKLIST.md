# System Testing Checklist

## 🎓 Student User Journey

### Registration & Login
- [ ] Student can access login page
- [ ] Student can login with valid credentials
- [ ] Invalid credentials show error message
- [ ] Student redirected to dashboard after login

### Course Management
- [ ] Student can view enrolled courses
- [ ] Student can browse available courses
- [ ] Student can enroll in new course
- [ ] Student can view course details
- [ ] Student can see course activities

### Activity Participation
- [ ] Student can view poll activities
- [ ] Student can submit poll responses
- [ ] Student can view word cloud activities
- [ ] Student can submit text for word cloud
- [ ] Student can view quiz activities
- [ ] Student can submit quiz answers
- [ ] Submission timestamps display correctly in HK time

### Dashboard
- [ ] Student dashboard shows statistics
- [ ] Recent activities display correctly
- [ ] Progress tracking works

## 👨‍🏫 Teacher User Journey

### Login & Dashboard
- [ ] Teacher can login
- [ ] Dashboard shows teacher's courses
- [ ] Statistics display correctly

### Course Management
- [ ] Teacher can create new course
- [ ] Teacher can edit course details
- [ ] Teacher can delete course
- [ ] Teacher can view enrolled students

### Activity Creation
- [ ] Teacher can create poll activity
- [ ] Teacher can create word cloud activity
- [ ] Teacher can create quiz activity
- [ ] AI generation works for activities
- [ ] Activities appear in course immediately

### Response Management
- [ ] Teacher can view student responses
- [ ] Response statistics display correctly
- [ ] Teacher can download response data
- [ ] Real-time updates work

## 🔐 Security Testing

### Authentication
- [ ] Unauthenticated users redirected to login
- [ ] Sessions expire appropriately
- [ ] Password hashing works
- [ ] Logout clears session

### Authorization
- [ ] Students cannot access teacher functions
- [ ] Teachers cannot access admin functions
- [ ] Cross-user data access prevented

## ⚡ Performance Testing

### Page Load Times
- [ ] Homepage loads < 2 seconds
- [ ] Dashboard loads < 3 seconds
- [ ] Course pages load < 3 seconds
- [ ] Activity pages load < 2 seconds

### Concurrent Users
- [ ] System handles 10 concurrent users
- [ ] No data corruption with concurrent access
- [ ] Response times acceptable under load

## 🌐 Cross-Browser Testing

### Chrome
- [ ] All features work in Chrome
- [ ] UI displays correctly

### Firefox
- [ ] All features work in Firefox
- [ ] UI displays correctly

### Safari (if available)
- [ ] All features work in Safari
- [ ] UI displays correctly

## 📱 Responsive Design

- [ ] Mobile view works (< 768px)
- [ ] Tablet view works (768px - 1024px)
- [ ] Desktop view works (> 1024px)

## 🐛 Error Handling

- [ ] 404 page displays for invalid URLs
- [ ] 500 errors handled gracefully
- [ ] Database errors show user-friendly messages
- [ ] Form validation works correctly

## 🔄 Integration Points

- [ ] MongoDB connection stable
- [ ] OpenAI API integration works
- [ ] File upload/download works
- [ ] Email notifications work (if implemented)

## ✅ Sign Off

- Tester Name: _______________
- Date: _______________
- Overall Result: PASS / FAIL
- Notes: _______________