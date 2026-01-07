from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from django.contrib.auth.forms import UserChangeForm


class SignUpForm(UserCreationForm):
	email = forms.EmailField(label="", widget=forms.TextInput(attrs={'class':'input input-bordered w-full', 'placeholder':'Email Address'}))
	first_name = forms.CharField(label="", max_length=100, widget=forms.TextInput(attrs={'class':'input input-bordered w-full', 'placeholder':'First Name'}))
	last_name = forms.CharField(label="", max_length=100, widget=forms.TextInput(attrs={'class':'input input-bordered w-full', 'placeholder':'Last Name'}))


	class Meta:
		model = User
		fields = ('username', 'first_name', 'last_name', 'email', 'password1', 'password2')


	def __init__(self, *args, **kwargs):
		super(SignUpForm, self).__init__(*args, **kwargs)

		self.fields['username'].widget.attrs['class'] = 'input input-bordered w-full'
		self.fields['username'].widget.attrs['placeholder'] = 'User Name'
		self.fields['username'].label = ''
		self.fields['username'].help_text = '<small class="text-sm text-gray-500">Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.</small>'

		self.fields['password1'].widget.attrs['class'] = 'input input-bordered w-full'
		self.fields['password1'].widget.attrs['placeholder'] = 'Password'
		self.fields['password1'].label = ''
		self.fields['password1'].help_text = '<ul class="text-sm text-gray-500"><li>Your password can\'t be too similar to your other personal information.</li><li>Your password must contain at least 8 characters.</li><li>Your password can\'t be a commonly used password.</li><li>Your password can\'t be entirely numeric.</li></ul>'

		self.fields['password2'].widget.attrs['class'] = 'input input-bordered w-full'
		self.fields['password2'].widget.attrs['placeholder'] = 'Confirm Password'
		self.fields['password2'].label = ''
		self.fields['password2'].help_text = '<small class="text-sm text-gray-500">Enter the same password as before, for verification.</small>'	


class ProfileForm(UserChangeForm):
	password = None
	class Meta:
		model = User
		fields = ('first_name', 'last_name', 'email')
		widgets = {
			'first_name': forms.TextInput(attrs={'class':'input input-bordered w-full','placeholder':'Prénom'}),
			'last_name': forms.TextInput(attrs={'class':'input input-bordered w-full','placeholder':'Nom'}),
			'email': forms.EmailInput(attrs={'class':'input input-bordered w-full','placeholder':'Email'}),
		}

	def __init__(self, *args, **kwargs):
		super().__init__(*args, **kwargs)
		# remove password field inherited from UserChangeForm
		if 'password' in self.fields:
			self.fields.pop('password')


