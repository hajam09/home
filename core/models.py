from datetime import timedelta

from django.db import models
from django.utils import timezone
from django.utils.translation import gettext_lazy as _


class BaseModel(models.Model):
    createdDateTime = models.DateTimeField(blank=True, null=True, default=timezone.now)
    modifiedDateTime = models.DateTimeField(blank=True, null=True, auto_now=True)

    class Meta:
        abstract = True


class Tag(models.Model):
    name = models.CharField(max_length=2048, unique=True)

    def __str__(self):
        return self.name


class CatPurchases(models.Model):
    class Retailer(models.TextChoices):
        AMAZON = 'AMAZON', _('Amazon')
        EBAY = 'EBAY', _('eBay')
        BITIBA = 'BITIBA', _('Bitiba')
        ZOOPLUS = 'ZOOPLUS', _('Zooplus')
        PETSHOP = 'PETSHOP', _('PetShop')
        TIKTOK = 'TIKTOK', _('TikTok')
        VETSHOP = 'VETSHOP', _('VetShop')
        OTHER = 'OTHER', _('Other')

    class Brand(models.TextChoices):
        PURINA_ONE = 'PURINA_ONE', _('PurinaOne')
        IAMS = 'IAMS', _('Iams')
        FELIX = 'FELIX', _('Felix')
        WHISKAS = 'WHISKAS', _('Whiskas')
        FRONTLINE = 'FRONTLINE', _('Frontline')
        DRONTAL = 'DRONTAL', _('Drontal')
        OTHER = 'OTHER', _('Other')

    class Item(models.TextChoices):
        WET_FOOD = 'WET_FOOD', _('Wet Food')
        DRY_FOOD = 'DRY_FOOD', _('Dry Food')
        FLEA = 'FLEA', _('Flea')
        WORMER = 'WORMER', _('Wormer')
        OTHER = 'OTHER', _('Other')

    class Meta:
        verbose_name = 'Cat Purchases'
        verbose_name_plural = 'Cat Purchases'
        ordering = ('-date',)

    retailer = models.CharField(max_length=32, choices=Retailer.choices, default=Retailer.OTHER)
    date = models.DateField()
    brand = models.CharField(max_length=32, choices=Brand.choices, default=Brand.OTHER)
    item = models.CharField(max_length=32, choices=Item.choices, default=Item.OTHER)
    pouchPerBox = models.PositiveSmallIntegerField()
    unitWeight = models.PositiveSmallIntegerField()
    quantity = models.PositiveSmallIntegerField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    tags = models.ManyToManyField(Tag, blank=True, related_name='catPurchasesTags')


class JournalEntry(BaseModel):
    title = models.CharField(max_length=2048, blank=True, null=True)
    content = models.TextField()
    tags = models.ManyToManyField(Tag, blank=True, related_name='journalEntryTags')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Journal Entry'
        verbose_name_plural = 'Journal Entries'
        ordering = ['-modifiedDateTime']


class InventoryItem(models.Model):
    class Category(models.TextChoices):
        OFFICE = 'OFFICE', _('Office - Stationery, paper, folders')
        ELECTRONIC = 'ELECTRONIC', _('Electronic - Electronic components and devices')
        COMPUTER = 'COMPUTER', _('Computer - PCs, laptops, peripherals')
        NETWORKING = 'NETWORKING', _('Networking - Routers, switches, access points')
        AUDIO_VIDEO = 'AUDIO_VIDEO', _('Audio / Video - Speakers, microphones, monitors')
        CABLE = 'CABLE', _('Cable - USB, HDMI, Ethernet cables')
        WIRE = 'WIRE', _('Wire - Electrical wire and wiring')
        ADAPTER = 'ADAPTER', _('Adapter - Converters, dongles, connectors')
        POWER = 'POWER', _('Power - Chargers, power supplies, batteries')
        STORAGE = 'STORAGE', _('Storage - Hard drives, SSDs, USB drives')
        TOOLS = 'TOOLS', _('Tools - Hand tools and power tools')
        HARDWARE = 'HARDWARE', _('Hardware - Screws, bolts, nuts, brackets')
        FURNITURE = 'FURNITURE', _('Furniture - Chairs, desks, shelving')
        CLEANING = 'CLEANING', _('Cleaning - Cleaning supplies and equipment')
        SAFETY = 'SAFETY', _('Safety - Gloves, goggles, protective equipment')
        CONSUMABLES = 'CONSUMABLES', _('Consumables - Items used up or replaced')
        ACCESSORIES = 'ACCESSORIES', _('Accessories - General accessories')
        MISCELLANEOUS = 'MISCELLANEOUS', _('Miscellaneous - Mixed or unusual items')
        UNKNOWN = 'UNKNOWN', _('Unknown - Not yet identified')
        OTHER = 'OTHER', _('Other - Does not fit an existing category')

    class Condition(models.TextChoices):
        WORKING = 'WORKING', _('Working')
        FAULTY = 'FAULTY', _('Faulty')
        DAMAGED = 'DAMAGED', _('Damaged')
        NEEDS_REPAIR = 'NEEDS_REPAIR', _('Needs repair')
        UNTESTED = 'UNTESTED', _('Untested')

    title = models.CharField(max_length=255)
    notes = models.TextField(blank=True)
    category = models.CharField(max_length=16, choices=Category.choices)
    condition = models.CharField(max_length=16, choices=Condition.choices, default=Condition.WORKING)
    location = models.CharField(max_length=255)
    quantity = models.PositiveIntegerField(default=1)
    tags = models.ManyToManyField(Tag, blank=True, related_name='inventoryItemTags')

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Inventory Item'
        verbose_name_plural = 'Inventory Items'
        ordering = ['title']


class MeterPoint(models.Model):
    class Supplier(models.TextChoices):
        BRITISH_GAS = 'BRITISH_GAS', _('British Gas')
        SCOTTISH_POWER = 'SCOTTISH_POWER', _('Scottish Power')
        OTHER = 'OTHER', _('Other')

    class UtilityMarket(models.TextChoices):
        ELECTRICITY = 'ELECTRICITY', _('Electricity')
        GAS = 'GAS', _('Gas')
        WATER = 'WATER', _('Water')

    class Tariff(models.TextChoices):
        STANDARD = 'STANDARD', _('Standard')
        SAFEGUARD_PAYG = 'SAFEGUARD_PAYG', _('Safeguard PAYG')
        OTHER = 'OTHER', _('Other')

    account = models.CharField(max_length=64)
    smartCardNumber = models.CharField(max_length=64)
    supplier = models.CharField(max_length=64, choices=Supplier.choices)
    identifier = models.CharField(max_length=64)
    utilityMarket = models.CharField(max_length=64, choices=UtilityMarket.choices)
    tariff = models.CharField(max_length=64, choices=Tariff.choices)

    class Meta:
        verbose_name = 'Meter Point'
        verbose_name_plural = 'Meter Points'

    def __str__(self):
        return f'{self.supplier} - {self.utilityMarket} - {self.identifier}'


class EnergyPayment(models.Model):
    class Channel(models.TextChoices):
        APP = 'APP', _('App')
        BANK = 'BANK', _('Bank')
        CHEQUE = 'CHEQUE', _('Cheque')
        ONLINE = 'ONLINE', _('Online')
        OTHER = 'OTHER', _('Other')
        PEAK_SAVE = 'PEAK_SAVE', _('PeakSave')
        PORTAL = 'PORTAL', _('Portal')
        WARM_HOME_DISCOUNT = 'WARM_HOME_DISCOUNT', _('Warm Home Discount')
        WEB = 'WEB', _('Web')

    date = models.DateField()
    time = models.TimeField()
    channel = models.CharField(max_length=32, blank=True, null=True, choices=Channel.choices)
    topUpCode = models.CharField(max_length=32, blank=True, null=True)
    amount = models.DecimalField(max_digits=6, decimal_places=2)
    meterPoint = models.ForeignKey(MeterPoint, null=True, on_delete=models.SET_NULL, related_name='energyPayments')

    class Meta:
        ordering = ['-date', '-time']
        verbose_name = 'Energy Payment'
        verbose_name_plural = 'Energy Payments'
        unique_together = ('date', 'time', 'channel', 'topUpCode', 'amount', 'meterPoint')


class MeterReading(models.Model):
    meterPoint = models.ForeignKey(MeterPoint, null=True, on_delete=models.SET_NULL, related_name='meterReadings')
    date = models.DateField()
    reading = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        ordering = ['-date', '-id']
        verbose_name = 'Meter Reading'
        verbose_name_plural = 'Meter Readings'
        unique_together = ('meterPoint', 'date', 'reading')


class Cat(BaseModel):
    name = models.CharField(max_length=1024, blank=True, null=True)
    breed = models.CharField(max_length=1024, blank=True, null=True)
    colour = models.CharField(max_length=1024, blank=True, null=True)
    microchip = models.CharField(max_length=1024, blank=True, null=True)
    additionalData = models.TextField(blank=True, null=True)
    dateOfBirth = models.DateField()
    tags = models.ManyToManyField(Tag, blank=True, related_name='catTags')

    class Meta:
        verbose_name = 'Cat'
        verbose_name_plural = 'Cats'


class Event(BaseModel):
    title = models.CharField(max_length=1024)
    description = models.TextField(blank=True, null=True)
    location = models.CharField(max_length=1024, blank=True, null=True)
    startDateTime = models.DateTimeField()
    endDateTime = models.DateTimeField()
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Event'
        verbose_name_plural = 'Events'
        ordering = ['completed', 'startDateTime']


class EventReminder(BaseModel):
    class IntervalUnit(models.TextChoices):
        MINUTES = 'minutes', 'Minutes'
        HOURS = 'hours', 'Hours'
        DAYS = 'days', 'Days'

    title = models.CharField(max_length=1024)
    message = models.TextField(blank=True, null=True)
    emails = models.TextField(help_text='Comma separated email addresses')
    eventDateTime = models.DateTimeField()
    startBeforeDays = models.PositiveIntegerField(null=True, blank=True,
                                                  help_text='Days before event to start reminders (default = 2)')
    intervalValue = models.PositiveIntegerField(help_text='Send reminder every X units')
    intervalUnit = models.CharField(max_length=10, choices=IntervalUnit.choices)
    nextReminderDateTime = models.DateTimeField(null=True, blank=True, help_text='Next scheduled reminder time')
    lastSentDate = models.DateField(null=True, blank=True)
    sentCountToday = models.PositiveIntegerField(default=0)
    completed = models.BooleanField(default=False)
    retryCount = models.PositiveIntegerField(default=0)
    lastFailureDateTime = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Event Reminder'
        verbose_name_plural = 'Event Reminders'
        ordering = ['eventDateTime']

    def getStartDateTime(self):
        days = self.startBeforeDays if self.startBeforeDays is not None else 2
        return self.eventDateTime - timedelta(days=days)

    def getIntervalDelta(self):
        if self.intervalUnit == self.IntervalUnit.MINUTES:
            return timedelta(minutes=self.intervalValue)
        if self.intervalUnit == self.IntervalUnit.HOURS:
            return timedelta(hours=self.intervalValue)
        return timedelta(days=self.intervalValue)

    def getEmailList(self):
        return [e.strip() for e in self.emails.split(',') if e.strip()]


class Goal(BaseModel):
    name = models.CharField(max_length=2048)

    def __str__(self):
        return self.name


class Task(models.Model):
    goal = models.ForeignKey(Goal, related_name='tasks', on_delete=models.CASCADE)
    name = models.CharField(max_length=2048)
    completed = models.BooleanField(default=False)

    def __str__(self):
        return self.name


class Expense(models.Model):
    item = models.CharField(max_length=255, blank=True)
    retailer = models.CharField(max_length=255, blank=True)
    category = models.CharField(
        max_length=255, blank=True,
        help_text='GROCERIES, APPLIANCES, TAKE_AWAY, ENTERTAINMENT, EAT_OUT, PERSONAL_CARE, HOUSING, DONATIONS, MISCELLANEOUS, TRAVEL, INDIA, PETS'
    )
    price = models.DecimalField(max_digits=6, decimal_places=2)
    date = models.DateField(default=timezone.localdate)
    tags = models.ManyToManyField(Tag, blank=True, related_name='expenses')

    class Meta:
        verbose_name = 'Expense'
        verbose_name_plural = 'Expenses'
        constraints = [
            models.UniqueConstraint(
                fields=['retailer', 'category', 'price', 'date'],
                name='idxExpenseRetailerCategoryPriceDate',
            ),
        ]
        