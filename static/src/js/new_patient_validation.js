document.getElementById('patientForm').addEventListener('submit', function(e) {
                    e.preventDefault(); // امنع الـ submit الافتراضي

                    // جلب القيم
                    var name = document.getElementById('name').value.trim();
                    var email = document.getElementById('email').value.trim();
                    var phone = document.getElementById('phone').value.trim();
                    var age = document.getElementById('age').value.trim();
                    var gender = document.getElementById('gender').value;

                    var isValid = true;

                    // Validation للـ Name
                    if (!name) {
                        document.getElementById('name').classList.add('is-invalid');
                        isValid = false;
                    } else {
                        document.getElementById('name').classList.remove('is-invalid');
                    }

                    // Validation للـ Email
                    if (!email) {
                        document.getElementById('email').classList.add('is-invalid');
                        isValid = false;
                    } else {
                        document.getElementById('email').classList.remove('is-invalid');
                    }

                    // Validation للـ Phone
                    if (!phone) {
                        document.getElementById('phone').classList.add('is-invalid');
                        isValid = false;
                    } else {
                        document.getElementById('phone').classList.remove('is-invalid');
                    }

                    // Validation للـ Age
                    if (!age || age <= 0) {
                        document.getElementById('age').classList.add('is-invalid');
                        isValid = false;
                    } else {
                        document.getElementById('age').classList.remove('is-invalid');
                    }

                    // Validation للـ Gender
                    if (!gender) {
                        document.getElementById('gender').classList.add('is-invalid');
                        isValid = false;
                    } else {
                        document.getElementById('gender').classList.remove('is-invalid');
                    }

                    // لو كل حاجة صح، ابعت الفورم
                    if (isValid) {
                        this.submit(); // ابعت للـ server
                    } else {
                        // عرض رسالة
//                        alert('Please fill all required fields!');
                    }
                });

                // Remove validation error on input
                ['name', 'email', 'phone', 'age', 'gender'].forEach(function(fieldId) {
                    document.getElementById(fieldId).addEventListener('input', function() {
                        this.classList.remove('is-invalid');
                    });
});

if (isValid) {
    // Disable the button
    document.getElementById('submitBtn').disabled = true;
    document.getElementById('submitBtn').innerHTML = '<i class="fa fa-spinner fa-spin"></i> Creating...';
    this.submit();
}