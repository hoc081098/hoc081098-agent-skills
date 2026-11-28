package example

import android.os.Bundle
import android.view.View
import android.widget.TextView
import androidx.fragment.app.Fragment
import androidx.lifecycle.lifecycleScope
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.collect
import kotlinx.coroutines.launch

private object InventoryCounts {
    val updates = MutableStateFlow(0)
}

class InventoryFragment : Fragment(android.R.layout.simple_list_item_1) {
    override fun onViewCreated(view: View, savedInstanceState: Bundle?) {
        super.onViewCreated(view, savedInstanceState)
        val countLabel = view.findViewById<TextView>(android.R.id.text1)
        viewLifecycleOwner.lifecycleScope.launch {
            InventoryCounts.updates.collect { countLabel.text = it.toString() }
        }
    }
}
