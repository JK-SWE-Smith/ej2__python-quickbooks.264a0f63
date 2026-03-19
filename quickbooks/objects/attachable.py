from .base import Ref, QuickbooksManagedObject, QuickbooksTransactionEntity, AttachableRef
from ..client import QuickBooks
from ..mixins import DeleteMixin


from .base import Ref, QuickbooksManagedObject, QuickbooksTransactionEntity, AttachableRef
from ..client import QuickBooks
from ..mixins import DeleteMixin


class Attachable(DeleteMixin, QuickbooksManagedObject,
    QuickbooksTransactionEntity):
    """
    QBO definition: This page covers the Attachable, Upload, and Download resources used for attachment management. Attachments are supplemental information linked to a transaction or Item object. They can be files, notes, or a combination of both.
    In the case of file attachments, use an upload endpoint multipart request to upload the files to the QuickBooks attachment list and, optionally, to supply metadata for each via an attachable object. If meta data is not supplied with the upload request, the system creates it.
    In the case of a note, use the create attachable endpoint.
    For information about attachments, see the Attachments Developer Guide.
    """
    class_dict = {'EntityRef': Ref}
    list_dict = {'AttachableRef': AttachableRef}
    qbo_object_name = 'Attachable'

    def __init__(self):
        """Initialize an Attachable object with default attributes."""
        super(Attachable, self).__init__()
        self.FileName = None
        self.Note = None
        self.ContentType = None
        self.Size = None
        self.TempFileName = None
        self.AttachableRef = []

    def __str__(self):
        """Return string representation of the Attachable."""
        if self.FileName:
            return self.FileName
        elif self.Id:
            return "Attachable {}".format(self.Id)
        elif self.Note:
            return self.Note[:50] if len(self.Note) > 50 else self.Note
        return "Attachable"

    def to_ref(self):
        """Convert the Attachable to an AttachableRef for linking to other objects."""
        ref = AttachableRef()
        ref.EntityRef = Ref()
        ref.EntityRef.type = self.qbo_object_name
        ref.EntityRef.value = self.Id
        return ref

    def save(self, qb=None):
        """Save the Attachable to QuickBooks.
        
        Args:
            qb: QuickBooks client instance. If not provided, uses the default.
        
        Returns:
            The saved Attachable object with updated attributes from QuickBooks.
        """
        if qb is None:
            qb = QuickBooks()

        if hasattr(self, 'Id') and self.Id:
            # Update existing Attachable
            return qb.update_attachable(self)
        else:
            # Create new Attachable
            return qb.create_attachable(self)
